"""Measure decoder scores on new controls from the repository root."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import time
from importlib.metadata import distribution
from pathlib import Path

import torch
from PIL import Image

ROOT = Path.cwd()
sys.path[:0] = [str(ROOT / "tmid/src"), str(ROOT / "tools")]
import generate_unmarked as generator  # noqa: E402
from tmid.codec import EncodingPlan, Identifier, Scheme, plan  # noqa: E402
from tmid.model_p import ModelP  # noqa: E402
from tmid.operations import _classify  # noqa: E402

PIN = "4c60b9fdb4125fca3001f0803e6890a6b55371ac"
FAMILIES = ("rings", "shapes", "text", "texture")
QUALITIES = (0, 75, 50, 30, 20, 10, 5)
HEADER = (
    "seed",
    "family",
    "format",
    "expected_scheme",
    "expected_kind",
    "expected_id",
    "status",
    "observed_scheme",
    "observed_kind",
    "observed_id_json",
    "mean_abs_logit",
    "p10_abs_logit",
    "schema_min_abs_logit",
    "corrected_bits",
    "correction_capacity",
    "reencoding_distance",
    "file_sha256",
)


def example(index: int, mode: int) -> EncodingPlan:
    # Rotate types within every four-source block of a single image family.
    n = index // 4
    letters = "ABCDEFGHIJKLMNOP"
    value = (
        (letters[n] + "ABCDEFGHIJKLM")[: (6, 9, 12, 14)[mode]],
        "A" + f"{index:0{(5, 8, 9, 10)[mode]}d}",
        "x" + f"{index:0{(3, 7, 8, 9)[mode]}d}",
        (
            str(10_000 + index),
            f"x{index + 7000:06d}",
            str((1 << 40) + index),
            f"x{index + 7000:09d}",
        )[mode],
    )[n % 4]
    item = plan(value, case_sensitive=True)
    if item.scheme is not tuple(Scheme)[mode]:
        raise ValueError((mode, value, item.scheme))
    return item


def scan(
    writer: csv.writer,
    model: ModelP,
    index: int,
    item: EncodingPlan | None,
) -> None:
    with generator.make_source(index) as original:
        source = (
            model.encode(original, item.bits, strength=1.5) if item else original.copy()
        )
    with source:
        for quality in QUALITIES if item else QUALITIES[:2]:
            with io.BytesIO() as buf:
                if quality:
                    source.save(buf, "JPEG", quality=quality, subsampling=2)
                else:
                    source.save(buf, "PNG", compress_level=1)
                digest = hashlib.sha256(buf.getvalue()).hexdigest()
                buf.seek(0)
                with Image.open(buf) as image:
                    detected, signal = model.decode_with_stats(image)
            result = _classify(detected)
            accepted = isinstance(result, Identifier)
            if accepted:
                if item is None:
                    status = "false-id"
                elif (
                    result == item.identifier
                    and detected.scheme == item.scheme
                    and detected.bits == item.bits
                ):
                    status = "correct"
                else:
                    status = "wrong-id"
            else:
                status = result.value
            writer.writerow(
                (
                    generator.SEED + index,
                    FAMILIES[index % 4],
                    f"JPEG-{quality}" if quality else "PNG",
                    item.scheme.name if item else "",
                    item.identifier.kind.name if item else "",
                    str(item.identifier.value) if item else "",
                    status,
                    detected.scheme.name
                    if detected.detected and detected.scheme
                    else "",
                    result.kind.name if accepted else "",
                    json.dumps(str(result.value)) if accepted else "",
                    signal.mean_abs_logit,
                    signal.p10_abs_logit,
                    signal.schema_min_abs_logit,
                    signal.corrected_bits,
                    signal.correction_capacity,
                    signal.reencoding_distance,
                    digest,
                )
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    commit = json.loads(distribution("trustmark").read_text("direct_url.json") or "{}")
    if commit.get("vcs_info", {}).get("commit_id") != PIN:
        parser.error("the report requires the pinned Adobe Git installation")
    torch.set_num_threads(2)
    torch.set_num_interop_threads(1)
    torch.manual_seed(37)
    for mode in range(4):
        for i in range(64):
            example(i, mode)
    start = time.monotonic()
    with args.output.open("x", encoding="ascii", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(HEADER)
        for mode, scheme in enumerate(Scheme):
            model = ModelP(scheme=scheme)
            if model._model.decoder.device.type != "cpu":
                raise RuntimeError("use CPU for this protocol")
            generator.SEED = 23_010_000 + 64 * mode
            for i in range(64):
                scan(writer, model, i, example(i, mode))
                if (i + 1) % 16 == 0:
                    out.flush()
                    print(
                        scheme.name,
                        i + 1,
                        round(time.monotonic() - start, 2),
                        flush=True,
                    )
            if mode == 3:
                generator.SEED = 23_020_000
                for i in range(1024):
                    scan(writer, model, i, None)
                    if (i + 1) % 128 == 0:
                        out.flush()
                        print(
                            "unmarked",
                            i + 1,
                            round(time.monotonic() - start, 2),
                            flush=True,
                        )
            del model


if __name__ == "__main__":
    main()
