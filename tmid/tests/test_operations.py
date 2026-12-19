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
            Detection(True, "short", Scheme.BCH_SUPER),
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
        True, "0010" + "010111" + "0" * 30, Scheme.BCH_SUPER
    )
    with pytest.raises(ops.VerificationError, match="type or value mismatch"):
        ops.embed(source, dest, ops.plan("7"))
    assert dest.exists() and model.decode.call_count == 1


@pytest.mark.parametrize(
    "outcome",
    [
        "absent",
        "valid",
        "empty",
        "io",
        "inference",
        "transform",
        "partial",
        "alias",
        "exists",
    ],
)
def test_remove_saved(
    source: Path, outcome: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    from typing import BinaryIO

    dest = source.with_name("removed.jpg")
    before = source.read_bytes()
    original = ops.load
    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    model = factory.return_value
    result = Image.new("RGB", (20, 30), "blue")
    model.remove.return_value = result
    if outcome == "transform":
        model.remove.side_effect = ModelError("remover failure")
    if outcome == "exists":
        dest.write_bytes(b"keep me")
    elif outcome == "alias":
        dest.hardlink_to(source)
    elif outcome == "partial":

        def fail(
            im: Image.Image, fp: BinaryIO, *args: object, **kwargs: object
        ) -> None:
            fp.write(b"partial")
            raise OSError("write failure")

        monkeypatch.setattr(Image.Image, "save", fail)

    def reopen(path: Path) -> Image.Image:
        if path == dest and outcome == "io":
            raise ops.ImageError("cannot reopen")
        return original(path)

    monkeypatch.setattr(ops, "load", reopen)

    def decode(saved: Image.Image) -> Detection:
        # The source is red. Only the reopened blue result may be inspected.
        assert saved is not result and saved.getpixel((0, 0))[2] >= 250
        assert dest.is_file()
        if outcome == "inference":
            raise ModelError("decode failure")
        return Detection(
            outcome != "absent",
            "0" * 40 if outcome == "empty" else ops.plan("42").bits,
            Scheme.BCH_SUPER,
        )

    model.decode.side_effect = decode
    expected = {
        "absent": ops.InspectionStatus.NOT_DETECTED,
        "valid": Identifier(Kind.UInt36, 42),
        "empty": ops.InspectionStatus.INCOMPATIBLE,
    }
    if outcome in expected:
        assert ops.remove(source, dest) == expected[outcome]
    else:
        err = ModelError if outcome in ("inference", "transform") else ops.ImageError
        with pytest.raises(err) as exc:
            ops.remove(source, dest)
        if outcome == "transform":
            assert not dest.exists()
            result.close()
        else:
            assert str(dest) in str(exc.value) and "created" in str(exc.value)
            if outcome == "partial":
                assert dest.read_bytes() == b"partial" and "incomplete" in str(
                    exc.value
                )
            elif outcome in ("exists", "alias"):
                assert dest.read_bytes() == (
                    before if outcome == "alias" else b"keep me"
                )
                assert "not created" in str(exc.value)
            else:
                assert "readback failed" in str(exc.value)
                with Image.open(dest) as im:
                    im.verify()
    factory.assert_called_once_with(remover=True)
    model.remove.assert_called_once()
    assert source.read_bytes() == before
    assert model.decode.call_count == int(outcome in expected or outcome == "inference")
    for im in (
        result,
        model.remove.call_args.args[0],
        *(model.decode.call_args.args if model.decode.called else ()),
    ):
        with pytest.raises(ValueError):
            im.getpixel((0, 0))


@pytest.mark.parametrize(
    "got,expected",
    [
        (
            Detection(False, "0001" + "0" * 36, Scheme.BCH_SUPER),
            ops.InspectionStatus.NOT_DETECTED,
        ),
        (Detection(True, "", None), ops.InspectionStatus.INCOMPATIBLE),
        (
            Detection(True, "0" * 40, Scheme.BCH_SUPER),
            ops.InspectionStatus.INCOMPATIBLE,
        ),
        (Detection(True, "short", Scheme.BCH_3), ops.InspectionStatus.INCOMPATIBLE),
        (
            Detection(True, f"{0x24105C0000:040b}".ljust(75, "0"), Scheme.BCH_3),
            ops.InspectionStatus.INCOMPATIBLE,
        ),
        (
            Detection(False, f"{0x24105C0000:040b}".ljust(75, "0"), Scheme.BCH_3),
            ops.InspectionStatus.NOT_DETECTED,
        ),
        (
            Detection(False, f"{0x20000001000000000:068b}", Scheme.BCH_4),
            ops.InspectionStatus.NOT_DETECTED,
        ),
        (
            Detection(True, f"{0x20000001000000000:068b}", Scheme.BCH_4),
            ops.InspectionStatus.INCOMPATIBLE,
        ),
        (
            Detection(True, f"{0x90000001000000000:068b}", Scheme.BCH_4),
            Identifier(Kind.UInt64, 1 << 36),
        ),
        (
            Detection(True, f"{0x24105C0000:040b}", Scheme.BCH_SUPER),
            Identifier(Kind.ASCII6, "007"),
        ),
    ],
)
def test_measured_inspection(
    source: Path, monkeypatch: pytest.MonkeyPatch, got: Detection, expected: object
) -> None:
    from tmid.model_p import ReadStats

    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    model = factory.return_value
    ordinary = MagicMock()
    ordinary.decode.return_value = got
    with Image.new("RGB", (8, 8)) as im:
        assert ops.inspect_image(im, ordinary) == expected
    ordinary.decode_with_stats.assert_not_called()
    scheme = got.scheme if got.detected else None
    limit = {Scheme.BCH_3: 3, Scheme.BCH_4: 4, Scheme.BCH_SUPER: 8}.get(scheme)
    stats = (
        ReadStats(3.0, 2.0, 4.0, 0, limit, 0.0, 0)
        if limit is not None
        else ReadStats(3.0, 2.0, 4.0, None, None, None, None)
    )
    model.decode_with_stats.return_value = (got, stats)
    before = source.read_bytes()
    assert ops.inspect_with_stats(source) == (expected, scheme, stats)
    factory.assert_called_once_with()
    model.decode_with_stats.assert_called_once()
    model.decode.assert_not_called()
    assert source.read_bytes() == before
    with pytest.raises(ValueError):
        model.decode_with_stats.call_args.args[0].getpixel((0, 0))


def test_measured_inspection_failure(source: Path, model: MagicMock) -> None:
    model.decode_with_stats.side_effect = ModelError("missing decoder hook")
    with pytest.raises(ModelError, match="missing decoder hook"):
        ops.inspect_with_stats(source)
    model.decode.assert_not_called()
    with pytest.raises(ValueError):
        model.decode_with_stats.call_args.args[0].getpixel((0, 0))
