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
