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
