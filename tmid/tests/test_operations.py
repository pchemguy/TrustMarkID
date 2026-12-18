from pathlib import Path
from unittest.mock import MagicMock

import pytest
from PIL import Image

from tmid import operations as ops
from tmid.codec import Identifier, Kind, Scheme
from tmid.model_p import Detection, ModelError


@pytest.fixture()
def model(monkeypatch: pytest.MonkeyPatch) -> MagicMock:
    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    return factory.return_value


@pytest.fixture()
def source(tmp_path: Path) -> Path:
    src = tmp_path / "a.png"
    with Image.new("RGB", (20, 30), "red") as im:
        im.save(src)
    return src


@pytest.mark.parametrize(
    "got,expected",
    [
        (
            Detection(False, "0001" + "0" * 36, Scheme.BCH_SUPER),
            ops.InspectionStatus.NOT_DETECTED,
        ),
        (Detection(False, "ignored", None), ops.InspectionStatus.NOT_DETECTED),
        (Detection(True, "unknown", None), ops.InspectionStatus.INCOMPATIBLE),
        (
            Detection(True, "reserved", Scheme.BCH_SUPER),
            ops.InspectionStatus.INCOMPATIBLE,
        ),
        (
            Detection(True, "0" * 40, Scheme.BCH_SUPER),
            ops.InspectionStatus.INCOMPATIBLE,
        ),
        (
            Detection(True, "0001" + "0" * 36, Scheme.BCH_SUPER),
            Identifier(Kind.UInt36, 0),
        ),
    ],
)
def test_inspection(
    model: MagicMock, source: Path, got: Detection, expected: object
) -> None:
    model.decode.return_value = got
    assert ops.inspect(source) == expected
    with pytest.raises(ValueError):
        model.decode.call_args.args[0].getpixel((0, 0))


def test_propagate(model: MagicMock, source: Path) -> None:
    model.decode.side_effect = ModelError("failure")
    with pytest.raises(ModelError):
        ops.inspect(source)
    with pytest.raises(ValueError):
        model.decode.call_args.args[0].getpixel((0, 0))


@pytest.mark.parametrize(
    "outcome", ["ok", "wrong", "absent", "incompatible", "version", "error", "io"]
)
@pytest.mark.parametrize("suffix", [".png", ".jpeg"])
def test_verify_saved(
    suffix: str,
    model: MagicMock,
    source: Path,
    outcome: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    dest = source.with_suffix(".copy" + suffix)
    before = source.read_bytes()
    original = ops.load

    def reload(path: Path) -> Image.Image:
        if path == dest and outcome == "io":
            raise ops.ImageError("cannot reopen")
        return original(path)

    monkeypatch.setattr(ops, "load", reload)
    planned = ops.plan("42")
    encoded = Image.new("RGB", (20, 30), "blue")
    model.encode.return_value = encoded

    def decode(im: Image.Image) -> Detection:
        assert im is not encoded
        assert im.getpixel((0, 0))[2] >= 250
        with Image.open(dest) as saved:
            assert saved.format == ("PNG" if suffix == ".png" else "JPEG")
            assert im.getpixel((0, 0)) == saved.getpixel((0, 0))
        if outcome == "error":
            raise ModelError("inference failed")
        scheme = Scheme.BCH_4 if outcome == "version" else Scheme.BCH_SUPER
        bits = {"wrong": "0001" + "0" * 36, "incompatible": "0" * 40}.get(
            outcome, planned.bits
        )
        return Detection(outcome != "absent", bits, scheme)

    model.decode.side_effect = decode
    if outcome == "ok":
        ops.embed(source, dest, planned)
    else:
        expected = {"io": ops.ImageError, "error": ModelError}.get(
            outcome, ops.VerificationError
        )
        with pytest.raises(expected) as e:
            ops.embed(source, dest, planned)
        assert "created" in str(e.value) and str(dest) in str(e.value)
    assert source.read_bytes() == before and dest.is_file()
    assert model.encode.call_count == 1
    assert model.decode.call_count == (0 if outcome == "io" else 1)
    for image in [encoded, model.encode.call_args.args[0]]:
        with pytest.raises(ValueError):
            image.getpixel((0, 0))


def test_same_path(model: MagicMock, source: Path) -> None:
    before = source.read_bytes()
    model.encode.side_effect = lambda im, *args, **kwargs: im.copy()
    with pytest.raises(ops.ImageError, match="not created"):
        ops.embed(source, source, ops.plan("42"))
    assert source.read_bytes() == before and not model.decode.called


def test_reject_numeric_text_for_integer(model: MagicMock, source: Path) -> None:
    dest = source.with_name("wrong.png")
    model.encode.side_effect = lambda im, *args, **kwargs: im.copy()
    model.decode.return_value = Detection(
        True, "0110" + "010111" + "0" * 30, Scheme.BCH_SUPER
    )
    with pytest.raises(ops.VerificationError, match="type or value mismatch"):
        ops.embed(source, dest, ops.plan("7"))
    assert dest.exists() and model.decode.call_count == 1
