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


@pytest.mark.parametrize(
    "suffix,fmt", [(".PnG", "PNG"), (".JpG", "JPEG"), (".jPeG", "JPEG")]
)
def test_exclusive_output(tmp_path: Path, suffix: str, fmt: str) -> None:
    from tmid.images import save_new

    out = tmp_path / ("copy" + suffix)
    with Image.new("RGB", (31, 19), "blue") as im:
        im.info["exif"] = b"metadata"
        save_new(out, im)
        with Image.open(out) as copy:
            assert copy.format == fmt and copy.mode == "RGB" and copy.size == im.size
            assert "exif" not in copy.info
        before = out.read_bytes()
        for target in (out, out.parent / "." / out.name):
            with pytest.raises(ImageError, match="not created"):
                save_new(target, im)
            assert out.read_bytes() == before
        with pytest.raises(ImageError, match="suffix"):
            save_new(tmp_path / "x.gif", im)
        assert not (tmp_path / "x.gif").exists()


@pytest.mark.parametrize("kind", ["race", "write", "close"])
@pytest.mark.parametrize("suffix,magic", [(".png", b"\x89PNG"), (".jpg", b"\xff\xd8")])
def test_save_failure(
    suffix: str,
    magic: bytes,
    kind: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from typing import BinaryIO

    from tmid.images import save_new

    out = tmp_path / ("x" + suffix)
    original = Path.open

    class BadClose:
        def __enter__(self) -> object:
            self.handle = original(out, "xb")
            return self.handle

        def __exit__(self, *args: object) -> None:
            self.handle.close()
            raise OSError("close failure")

    def create(path: Path, mode: str, *args: object, **kwargs: object) -> object:
        if mode == "xb":
            if kind == "race":
                with original(path, "xb") as fp:
                    fp.write(b"winner")
            if kind == "close":
                return BadClose()
        return original(path, mode)

    monkeypatch.setattr(Path, "open", create)
    if kind == "write":

        def fail(
            im: Image.Image, fp: BinaryIO, *args: object, **kwargs: object
        ) -> None:
            fp.write(b"partial")
            raise OSError("full disk")

        monkeypatch.setattr(Image.Image, "save", fail)
    with Image.new("RGB", (7, 5)) as im, pytest.raises(ImageError) as exc:
        save_new(out, im)
    assert str(out) in str(exc.value)
    if kind == "race":
        assert "not created" in str(exc.value) and out.read_bytes() == b"winner"
    else:
        assert "incomplete" in str(exc.value)
        assert out.read_bytes().startswith(b"partial" if kind == "write" else magic)
    out.unlink()


@pytest.mark.parametrize("mode", ["RGB", "L", "CMYK"])
def test_jpeg_content(tmp_path: Path, mode: str) -> None:
    path = tmp_path / "input.png"
    exif = Image.Exif()
    exif[274] = 6
    exif[270] = "description"
    with Image.new("RGB", (60, 40), "white") as chart:
        chart.paste("black", (0, 0, 30, 40))
        with chart.convert(mode) as im:
            im.save(path, "JPEG", exif=exif)
    before = path.read_bytes()
    path.chmod(0o444)
    try:
        with load(path) as im:
            assert im.size == (40, 60) and im.mode == "RGB"
            assert max(im.getpixel((15, 10))) < 8
            assert min(im.getpixel((15, 50))) > 245
            assert not im.getexif() and "exif" not in im.info
        assert path.read_bytes() == before
    finally:
        path.chmod(0o644)
    path.unlink()


def test_truncated_jpeg(tmp_path: Path) -> None:
    path = tmp_path / "bad.jpg"
    with Image.new("RGB", (160, 120), "brown") as im:
        im.save(path)
    path.write_bytes(path.read_bytes()[:-30])
    with pytest.raises(ImageError, match="bad.jpg"):
        load(path)
    path.unlink()
