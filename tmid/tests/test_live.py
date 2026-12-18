"""Opt-in CPU/GPU checks. These may download Adobe weights."""

import os
import subprocess
from importlib.metadata import distribution
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

pytestmark = [
    pytest.mark.live,
    pytest.mark.timeout(300),
    pytest.mark.skipif(
        os.environ.get("TMID_LIVE") != "1",
        reason="set TMID_LIVE=1 to run Adobe inference",
    ),
]


def cover() -> Image.Image:
    """Synthetic 512-pixel test chart with gradients, edges and small features."""
    ramp = Image.linear_gradient("L").resize((512, 512))
    im = Image.merge(
        "RGB",
        (
            ramp,
            ramp.transpose(Image.Transpose.ROTATE_90),
            ramp.transpose(Image.Transpose.FLIP_TOP_BOTTOM),
        ),
    )
    draw = ImageDraw.Draw(im)
    for k in range(3, 245, 11):
        draw.ellipse(
            (256 - k, 256 - k, 256 + k, 256 + k), outline=(190, 80, k), width=3
        )
    return im


def invoke(installed: tuple[Path, dict[str, str]], cwd: Path, *argv: str) -> str:
    script, env = installed
    child = env.copy()
    child.pop("TMID_FORBID_MODEL")
    deps = str(distribution("trustmark").locate_file(""))
    child["PYTHONPATH"] += os.pathsep + deps
    result = subprocess.run(
        [script, *argv], env=child, cwd=cwd, text=True, capture_output=True
    )
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert not result.stderr
    return result.stdout


def test_independent_mark(
    installed: tuple[Path, dict[str, str]], tmp_path: Path
) -> None:
    from trustmark import TrustMark

    adobe = TrustMark(
        model_type="P",
        use_ECC=True,
        loadRemover=False,
        verbose=False,
        encoding_type=TrustMark.Encoding.BCH_SUPER,
    )
    bits = "0001" + "0" * 30 + "101010"
    with (
        cover() as im,
        adobe.encode(im, bits, MODE="binary", WM_STRENGTH=1.5) as marked,
    ):
        marked.save(tmp_path / "adobe42.png")
    assert invoke(installed, tmp_path, "read", "adobe42.png") == "42\n"


@pytest.mark.parametrize("value", ["68719476735", "68719476736"])
def test_integer_copies(
    installed: tuple[Path, dict[str, str]],
    tmp_path: Path,
    value: str,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from tmid.cli import main

    source = tmp_path / "original.png"
    dest = tmp_path / (value + ".png")
    with cover() as original:
        original.save(source)
    before = source.read_bytes()
    assert main(["embed", str(source), value, "-o", str(dest)]) == 0
    out, err = capsys.readouterr()
    assert (out, err) == ("verified\n", "")
    assert source.read_bytes() == before
    assert invoke(installed, tmp_path, "read", str(dest)) == value + "\n"
