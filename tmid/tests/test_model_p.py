"""Verify the boundary with Adobe without network access."""

import sys
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from PIL import Image

from tmid.codec import Scheme
from tmid.model_p import Detection, ModelError, ModelP


@pytest.fixture()
def adobe(monkeypatch: pytest.MonkeyPatch) -> MagicMock:
    cls = MagicMock()
    cls.Encoding = SimpleNamespace(BCH_SUPER=0, BCH_5=1, BCH_4=2, BCH_3=3)
    monkeypatch.setitem(sys.modules, "trustmark", SimpleNamespace(TrustMark=cls))
    return cls


@pytest.mark.parametrize(
    "version,expected",
    [
        (0, Scheme.BCH_SUPER),
        (1, Scheme.BCH_5),
        (2, Scheme.BCH_4),
        (3, Scheme.BCH_3),
        (42, None),
    ],
)
def test_detection(adobe: MagicMock, version: int, expected: Scheme | None) -> None:
    model = ModelP()
    opts = adobe.call_args.kwargs
    assert (
        opts["model_type"] == "P"
        and opts["use_ECC"] is True
        and opts["loadRemover"] is False
    )
    adobe.return_value.decode.return_value = ("bad bits", True, version)
    with Image.new("RGB", (7, 9)) as im:
        assert model.decode(im) == Detection(True, "bad bits", expected)
        adobe.return_value.decode.assert_called_once_with(im, MODE="binary")


@pytest.mark.parametrize(
    "result",
    [
        (),
        ("0", True),
        [1, False, 0],
        (b"1", True, 0),
        ("", 1, 1),
        ("", False, None),
        ("1", True, False),
    ],
)
def test_malformed(adobe: MagicMock, result: object) -> None:
    adobe.return_value.decode.return_value = result
    with Image.new("RGB", (4, 4)) as im, pytest.raises(ModelError):
        ModelP().decode(im)


def test_model_failures(adobe: MagicMock) -> None:
    adobe.return_value.decode.side_effect = RuntimeError("GPU")
    with Image.new("RGB", (5, 5)) as im, pytest.raises(ModelError, match="GPU"):
        ModelP().decode(im)
    adobe.return_value.decoder = None
    with pytest.raises(ModelError, match="decoder"):
        ModelP()
    adobe.side_effect = ImportError("torch")
    with pytest.raises(ModelError, match="torch"):
        ModelP()


@pytest.mark.parametrize(
    "scheme,strength", [(Scheme.BCH_SUPER, 1.5), (Scheme.BCH_4, 0.8)]
)
def test_encode(adobe: MagicMock, scheme: Scheme, strength: float) -> None:
    model = ModelP(scheme=scheme)
    assert adobe.call_args.kwargs["encoding_type"] == getattr(
        adobe.Encoding, scheme.name
    )
    impl = adobe.return_value
    impl.schemaCapacity.return_value = scheme.capacity
    bits = "0" * scheme.capacity
    with Image.new("RGB", (20, 20)) as original, original.copy() as copy:
        impl.encode.return_value = copy
        assert model.encode(original, bits, strength=strength) is copy
        impl.encode.assert_called_once_with(
            original, bits, MODE="binary", WM_STRENGTH=strength
        )
        impl.encode.return_value = original
        with pytest.raises(ModelError):
            model.encode(original, bits, strength=strength)


@pytest.mark.parametrize("count,capacity", [(39, 40), (41, 40), (40, 61), (61, 61)])
def test_never_truncate(adobe: MagicMock, count: int, capacity: int) -> None:
    adobe.return_value.schemaCapacity.return_value = capacity
    with Image.new("RGB", (6, 6)) as im, pytest.raises(ModelError, match="capacity"):
        ModelP(scheme=Scheme.BCH_SUPER).encode(im, "1" * count, strength=1.5)
    adobe.return_value.encode.assert_not_called()


def test_encoder_required_for_write(adobe: MagicMock) -> None:
    adobe.return_value.encoder = None
    ModelP()
    with pytest.raises(ModelError, match="encoder"):
        ModelP(scheme=Scheme.BCH_4)


def test_remover(adobe: MagicMock) -> None:
    model = ModelP(remover=True)
    adobe.assert_called_once_with(
        model_type="P", use_ECC=True, loadRemover=True, verbose=False
    )
    remove = adobe.return_value.remove_watermark
    with Image.new("RGB", (10, 10), "blue") as original, original.copy() as separate:
        before = original.tobytes()
        remove.return_value = separate
        assert model.remove(original) is separate
        remove.assert_called_once_with(original)
        assert original.tobytes() == before
        remove.return_value = original
        with pytest.raises(ModelError, match="separate"):
            model.remove(original)
        remove.return_value = None
        with pytest.raises(ModelError):
            model.remove(original)
        remove.side_effect = RuntimeError("inference failure")
        with pytest.raises(ModelError, match="inference failure"):
            model.remove(original)


def test_remover_is_optional(adobe: MagicMock) -> None:
    adobe.return_value.removal = None
    for scheme in (None, Scheme.BCH_4):
        model = ModelP(scheme=scheme)
        assert adobe.call_args.kwargs["loadRemover"] is False
        with (
            Image.new("RGB", (16, 16)) as im,
            pytest.raises(ModelError, match="remover"),
        ):
            model.remove(im)
    adobe.return_value.remove_watermark.assert_not_called()
    with pytest.raises(ModelError, match="remover weights"):
        ModelP(remover=True)
    adobe.return_value.decoder = None
    with pytest.raises(ModelError, match="decoder"):
        ModelP(remover=True)


def test_read_stats() -> None:
    from tmid.model_p import ReadStats, _summarize

    scores = [(-1.0) ** i * i for i in range(100)]
    assert _summarize(scores, (3, 8)) == ReadStats(49.5, 9.9, 98.0, 3, 8, 0.375)
    assert _summarize(scores[::-1], None) == ReadStats(49.5, 9.9, 0.0, None, None, None)
    # The two reserved version bits do not select the scheme.
    scores[-4:] = [0.0, 0.0, -8.0, -2.5]
    assert _summarize(scores, (0, 5)).schema_min_abs_logit == 2.5


@pytest.mark.parametrize("capacity", [8, 5, 4, 3])
def test_usage_bounds(capacity: int) -> None:
    from tmid.model_p import _summarize

    for used in (0, 1, capacity):
        measured = _summarize([-4.0] * 100, (used, capacity))
        assert measured.mean_abs_logit == measured.p10_abs_logit == 4.0
        assert measured.corrected_bits == used
        assert measured.correction_capacity == capacity
        assert measured.ecc_utilization == used / capacity


@pytest.mark.parametrize(
    "scores",
    [
        [0.0] * 99,
        [0.0] * 101,
        *[[1.0] * 99 + [float(x)] for x in ("inf", "-inf", "nan")],
    ],
)
def test_invalid_scores(scores: list[float]) -> None:
    from tmid.model_p import _summarize

    with pytest.raises(ValueError, match="scores"):
        _summarize(scores, None)


@pytest.mark.parametrize("corrections", [(-1, 3), (4, 3), (0, 0), (1, -1)])
def test_invalid_corrections(corrections: tuple[int, int]) -> None:
    from tmid.model_p import _summarize

    with pytest.raises(ValueError, match="correction"):
        _summarize([1.0] * 100, corrections)
