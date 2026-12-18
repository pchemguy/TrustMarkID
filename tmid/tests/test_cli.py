"""Command results and diagnostics."""

import json

import pytest

from tmid.cli import main


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["bad"],
        ["embed", "--dry-run", "img"],
        ["embed", "--dry-run", "img", ""],
        ["embed", "--dry-run", "img", "5", "extra"],
        ["embed", "img", "5"],
        ["embed", "--dry", "img", "1"],
        ["embed", "--dry-run", "img", "5", "--unknown"],
        *[
            ["embed", "--dry-run", "img", "42", "--strength", v]
            for v in ("0", "-1", "NaN", "inf", "1e500", "oops")
        ],
    ],
)
def test_invalid(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert main(args) == 2
    out, err = capsys.readouterr()
    assert not out and err


@pytest.mark.parametrize("args", [["-h"], ["embed", "--help"]])
def test_help(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert main(args) == 0
    out, err = capsys.readouterr()
    assert "usage: tmid" in out and not err


def test_maximum(capsys: pytest.CaptureFixture[str]) -> None:
    value = "18446744073709551615"
    assert main(["embed", "no.png", value, "--dry-run", "--strength", "0.8"]) == 0
    out, err = capsys.readouterr()
    assert not err and out.count("\n") == 1
    assert json.loads(out) == dict(
        identifier=value, encoding="UInt64", required_bits=68, scheme="BCH_4"
    )
