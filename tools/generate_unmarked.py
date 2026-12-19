"""Recreate the never-watermarked TrustMarkID test images. See tools/README.md."""

import argparse
import csv
import hashlib
import random
import sys
from collections.abc import Iterator
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

RESOURCES = Path(__file__).resolve().parent / "unmarked"
SEED = 20261219
COUNT = 1024
SIZE = (512, 512)


def make_source(index: int) -> Image.Image:
    """Draw one independent RGB source. The order of RNG calls is significant."""
    seed = SEED + index
    rng = random.Random(seed)

    def color(low: int = 0, high: int = 255) -> tuple[int, int, int]:
        return rng.randint(low, high), rng.randint(low, high), rng.randint(low, high)

    # This first draw is part of the sequence even for replacement backgrounds.
    image = Image.new("RGB", SIZE, color(230))
    family = index % 4
    if family == 0:
        gradient = Image.new("RGB", (2, 2))
        gradient.putdata([color() for _ in range(4)])
        image = gradient.resize(SIZE, Image.Resampling.BILINEAR)
        draw = ImageDraw.Draw(image)
        x, y = rng.randint(165, 340), rng.randint(165, 340)
        step = rng.randint(7, 22)
        for radius in range(3, 310, step):
            box = (x - radius, y - radius, x + radius, y + radius)
            draw.ellipse(box, outline=color(), width=rng.randint(1, 6))
    elif family == 1:
        draw = ImageDraw.Draw(image)
        for _ in range(rng.randint(35, 145)):
            x, y = rng.randint(0, 511), rng.randint(0, 511)
            w, h = rng.randint(8, 120), rng.randint(8, 120)
            shape = rng.choice((draw.ellipse, draw.rectangle))
            shape((x, y, x + w, y + h), fill=color(), outline=color())
    elif family == 2:
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(
            str(RESOURCES / "DejaVuSansMono.ttf"), rng.randint(12, 17)
        )
        title = f"SAMPLE    {rng.randint(0, 999999):06d}"
        draw.text((25, 20), title, fill=color(0, 120), font=font)
        for y in range(60, 480, rng.randint(18, 32)):
            draw.line((20, y, 490, y), fill=color(80, 200), width=1)
            # Two spaces at the end preserve the sampling distribution.
            text = "".join(
                rng.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ  ", k=rng.randint(8, 18))
            )
            draw.text((20, y + 2), text, fill=color(0, 70), font=font)
            values = f"{rng.randint(0, 9999):5d}     {rng.random() * 3000:7.2f}"
            draw.text((315, y + 2), values, fill=color(0, 70), font=font)
    else:
        noise = np.random.default_rng(seed)
        field = np.zeros((512, 512, 3), dtype=np.float32)
        exponent = rng.uniform(0.4, 1.2)
        for level in range(2, 10):
            size = 2**level
            tile = noise.integers(0, 256, (size, size, 3), dtype=np.uint8)
            layer = Image.fromarray(tile).resize(SIZE, Image.Resampling.BICUBIC)
            scale = 2 ** (-(level - 2) * exponent)
            field += (np.asarray(layer, dtype=np.float32) - 127.5) * scale
        image = Image.fromarray(np.clip(field + 128, 0, 255).astype(np.uint8))
    return image


def write_pair(index: int, output: Path) -> Iterator[Path]:
    image = make_source(index)
    for ext in ("png", "jpg"):
        path = output / f"{index:04d}.{ext}"
        with path.open("xb") as stream:
            if ext == "png":
                image.save(stream, format="PNG", compress_level=1)
            else:
                image.save(stream, format="JPEG", quality=75, subsampling=2)
        yield path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "output",
        type=Path,
        nargs="?",
        default=Path("samples"),
        help="output directory (default: samples)",
    )
    parser.add_argument(
        "--source",
        type=int,
        action="append",
        help="source index from 0 to 1023, repeatable (default: all)",
    )
    args = parser.parse_args()
    indices = sorted(set(args.source)) if args.source else range(COUNT)
    if not all(0 <= i < COUNT for i in indices):
        parser.error("source index must be from 0 to 1023")

    with (RESOURCES / "reference.csv").open(encoding="ascii", newline="") as handle:
        reference = {row["filename"]: row for row in csv.DictReader(handle)}
    for i in indices:
        for ext in ("png", "jpg"):
            name = f"{i:04d}.{ext}"
            if name not in reference:
                parser.error(f"missing reference for {name}")
            if (args.output / name).exists():
                parser.error(
                    f"{args.output / name} already exists, choose a fresh directory"
                )

    args.output.mkdir(parents=True, exist_ok=True)
    total = len(indices) * 2
    pixels_ok = files_ok = 0
    for n, i in enumerate(indices, 1):
        for path in write_pair(i, args.output):
            expected = reference[path.name]
            with Image.open(path) as decoded:
                pixel_hash = hashlib.sha256(
                    decoded.convert("RGB").tobytes()
                ).hexdigest()
            file_hash = hashlib.sha256(path.read_bytes()).hexdigest()
            pixel_match = pixel_hash == expected["pixel_sha256"]
            file_match = file_hash == expected["file_sha256"]
            pixels_ok += pixel_match
            files_ok += file_match
            if not (pixel_match and file_match):
                print(
                    f"{path}: pixel match={pixel_match}, file match={file_match}",
                    file=sys.stderr,
                )
        if n % 256 == 0:
            print(f"Generated {n} of {len(indices)} source pairs", flush=True)
    print(f"Matching RGB images: {pixels_ok}/{total}")
    print(f"Matching files: {files_ok}/{total}")
    return 0 if pixels_ok == files_ok == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
