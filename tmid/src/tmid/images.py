"""Read images into detached, oriented RGB pixels."""

from pathlib import Path

from PIL import Image, ImageOps


class ImageError(Exception):
    """An image or file operation failed."""


def load(path: Path) -> Image.Image:
    """Leave the caller an owned image, with no open file or source metadata."""
    try:
        with Image.open(path, formats=("PNG",)) as source:
            if getattr(source, "n_frames", 1) != 1:
                raise ValueError("expected a single frame")
            if "A" in source.getbands() or "transparency" in source.info:
                with source.convert("RGBA") as rgba:
                    with rgba.getchannel("A") as alpha:
                        if alpha.getextrema() != (255, 255):
                            raise ValueError("transparent pixels are unsupported")
            with ImageOps.exif_transpose(source) as oriented:
                result = oriented.convert("RGB")
                result.info.clear()
                return result
    except Exception as e:
        raise ImageError(f"cannot load {path}: {e}") from e
