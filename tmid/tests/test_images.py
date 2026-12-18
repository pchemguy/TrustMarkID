from pathlib import Path

import pytest
from PIL import Image

from tmid.images import ImageError, load


@pytest.mark.parametrize("mode", ["RGB", "L", "RGBA", "P"])
def test_content_and_orientation(tmp_path: Path, mode: str) -> None:
    path = tmp_path / "opaque.dat"
    exif = Image.Exif()
    exif[274] = 6
    with Image.new(mode, (30, 20), "white") as im:
        im.save(path, format="PNG", exif=exif)
    original = path.read_bytes()
    path.chmod(0o444)
    try:
        with load(path) as img:
            assert img.size == (20, 30) and img.mode == "RGB"
            assert img.getpixel((0, 0)) == (255, 255, 255)
        assert path.read_bytes() == original
    finally:
        path.chmod(0o644)
    path.unlink()


@pytest.mark.parametrize(
    "case", ["alpha", "palette", "multi", "broken", "missing", "gif", "gray"]
)
def test_invalid_source(tmp_path: Path, case: str) -> None:
    src = tmp_path / "bad.png"
    with (
        Image.new("RGBA", (12, 12), "red") as a,
        Image.new("RGBA", (12, 12), "blue") as b,
    ):
        if case == "alpha":
            a.putpixel((1, 2), (2, 2, 2, 254))
            a.save(src)
        elif case == "palette":
            a.convert("P").save(src, transparency=0)
        elif case == "gray":
            a.convert("L").save(src, transparency=76)
        elif case == "multi":
            a.save(src, save_all=True, append_images=[b])
        elif case == "broken":
            src.write_bytes(b"bad")
        elif case == "gif":
            a.save(src, format="GIF")
    with pytest.raises(ImageError, match="bad.png"):
        load(src)
