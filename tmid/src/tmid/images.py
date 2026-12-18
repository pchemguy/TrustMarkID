"""Read images into detached, oriented RGB pixels."""

from pathlib import Path

from PIL import Image, ImageOps


class ImageError(Exception):
    """An image or file operation failed."""


def load(path: Path) -> Image.Image:
    """Leave the caller an owned image, with no open file or source metadata."""
    try:
        with Image.open(path, formats=("PNG", "JPEG")) as source:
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


def save_new(path: Path, image: Image.Image) -> None:
    """Write through an exclusive handle. Never unlink on failure."""
    suffix = path.suffix.lower()
    if suffix not in (".png", ".jpg", ".jpeg"):
        raise ImageError(f"{path} not created: unsupported output suffix")
    created = False
    try:
        with path.open("xb") as handle:
            created = True
            # Copy pixels alone to avoid propagating metadata from the source.
            with Image.new("RGB", image.size) as pixels:
                pixels.paste(image)
                if suffix == ".png":
                    pixels.save(handle, format="PNG")
                else:
                    # Limit compression loss and keep chroma at full resolution.
                    pixels.save(handle, format="JPEG", quality=95, subsampling=0)
    except Exception as e:
        state = "created and may be incomplete" if created else "not created"
        raise ImageError(f"{path} {state}: {e}") from e
