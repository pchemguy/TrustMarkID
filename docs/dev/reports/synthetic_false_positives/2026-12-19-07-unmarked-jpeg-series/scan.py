"""Scan one set of 10,240 unmarked sources as PNG and seven independent JPEGs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import multiprocessing as mp
import os
import platform
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from functools import cache
from importlib.metadata import distribution, version
from pathlib import Path
from typing import TYPE_CHECKING, Any

from PIL import Image

if TYPE_CHECKING:
    from torch import Tensor

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tmid/src")]
import generate_unmarked as generator  # noqa: E402
from tmid.model_p import ModelP  # noqa: E402
from tmid.operations import Identifier, _classify  # noqa: E402

PIN = "4c60b9fdb4125fca3001f0803e6890a6b55371ac"
SEED = 25_000_000
QUALITIES = (0, 75, 50, 30, 20, 15, 10, 5)
FAMILIES = ("rings", "shapes", "text", "texture")
N = 10_240
FIELDS = (
    "seed",
    "family",
    "file_sha256",
    "raw_bits",
    "status",
    "scheme",
    "kind",
    "identifier_json",
    "corrected_bits",
    "correction_capacity",
    "reencoding_distance",
    "mean_abs_logit",
    "p10_abs_logit",
    "schema_min_abs_logit",
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check(ok: bool, key: object) -> None:
    if not ok:
        raise ValueError(key)


def adobe() -> None:
    source = json.loads(distribution("trustmark").read_text("direct_url.json") or "{}")
    check(
        source.get("vcs_info", {}).get("commit_id") == PIN,
        "install the pinned Adobe Git revision",
    )


def label(q: int) -> str:
    return f"jpeg-{q}" if q else "png"


def encode(image: Image.Image, q: int) -> bytes:
    with io.BytesIO() as buf:
        if q:
            image.save(buf, "JPEG", quality=q, subsampling=2)
        else:
            image.save(buf, "PNG", compress_level=1)
        return buf.getvalue()


@cache
def reader() -> ModelP:
    import torch

    torch.set_num_threads(2)
    torch.set_num_interop_threads(1)
    model = ModelP()
    check(model._model.decoder.device.type == "cpu", "use CPU for this experiment")
    return model


def scan_chunk(start: int, stop: int) -> list[tuple[Any, ...]]:
    model = reader()
    generator.SEED = SEED
    raw: list[str] = []
    measurements = []

    def capture(module: object, inputs: object, output: Tensor) -> None:
        raw.append(
            "".join(
                "1" if value > 0 else "0" for value in output.detach().cpu().tolist()[0]
            )
        )

    with model._model.decoder.decoder.register_forward_hook(capture):
        for index in range(start, stop):
            seed = generator.SEED + index
            with generator.make_source(index) as source:
                for q in QUALITIES:
                    file = encode(source, q)
                    sha = digest(file)
                    with io.BytesIO(file) as buf, Image.open(buf) as image:
                        detection, stats = model.decode_with_stats(image)
                    check(len(raw) == 1 and len(raw[0]) == 100, (seed, q))
                    bits = raw.pop()
                    scores = (
                        stats.mean_abs_logit,
                        stats.p10_abs_logit,
                        stats.schema_min_abs_logit,
                    )
                    result = _classify(detection)
                    if isinstance(result, Identifier):
                        status = "accepted"
                        kind = result.kind.name
                        identifier = json.dumps(str(result.value))
                    else:
                        status = "rejected" if detection.detected else "not-detected"
                        kind = identifier = ""
                    measurements.append(
                        (
                            q,
                            seed,
                            FAMILIES[index % 4],
                            sha,
                            bits,
                            status,
                            detection.scheme.name
                            if detection.detected and detection.scheme
                            else "",
                            kind,
                            identifier,
                            stats.corrected_bits,
                            stats.correction_capacity,
                            stats.reencoding_distance,
                            *scores,
                        )
                    )
    return measurements


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="a new directory")
    parser.add_argument("--workers", type=int, default=4, choices=(1, 2, 4))
    args = parser.parse_args()
    adobe()
    os.environ.update(
        CUDA_VISIBLE_DEVICES="",
        OMP_NUM_THREADS="2",
        MKL_NUM_THREADS="2",
        OPENBLAS_NUM_THREADS="1",
    )
    # Populate the model cache once before the child processes start.
    model = ModelP()
    check(model._model.decoder.device.type == "cpu", "CPU required")
    del model
    files = {
        k: digest((ROOT / k).read_bytes())
        for k in ("tools/generate_unmarked.py", "tools/unmarked/DejaVuSansMono.ttf")
    }
    models = Path(str(distribution("trustmark").locate_file("trustmark/models")))
    weights = {
        k: digest((models / k).read_bytes())
        for k in ("encoder_P.ckpt", "decoder_P.ckpt", "trustmark_P.yaml")
    }
    meta = dict(
        python=platform.python_version(),
        adobe_commit=PIN,
        model="P",
        device="cpu",
        workers=args.workers,
        threads_per_worker=2,
        sources=N,
        first_seed=SEED,
        last_seed=SEED + N - 1,
        formats=[label(q) for q in QUALITIES],
        inputs=files,
        model_files=weights,
        binary=True,
        ecc=True,
        subsampling="4:2:0",
        packages={
            k: version(k)
            for k in ("torch", "torchvision", "numpy", "Pillow", "trustmark")
        },
    )
    args.output.mkdir()
    (args.output / "environment.json").write_text(
        json.dumps(meta, indent=2) + "\n", encoding="ascii"
    )
    start = time.monotonic()
    with ExitStack() as stack:
        outputs = {
            q: stack.enter_context(
                (args.output / f"{label(q)}.csv").open(
                    "x", encoding="ascii", newline=""
                )
            )
            for q in QUALITIES
        }
        writers = {q: csv.writer(f, lineterminator="\n") for q, f in outputs.items()}
        for writer in writers.values():
            writer.writerow(FIELDS)
        with ProcessPoolExecutor(
            max_workers=args.workers, mp_context=mp.get_context("spawn")
        ) as pool:
            batches = [pool.submit(scan_chunk, i, i + 16) for i in range(0, N, 16)]
            for n, future in enumerate(batches, 1):
                records = future.result()
                check(len(records) == 16 * len(QUALITIES), n)
                for q, *values in records:
                    writers[q].writerow(values)
                if n % 8 == 0:
                    for stream in outputs.values():
                        stream.flush()
                    print(
                        n * 16,
                        "sources",
                        n * 16 * 8,
                        "files",
                        round(time.monotonic() - start, 1),
                        "seconds",
                        flush=True,
                    )


if __name__ == "__main__":
    main()
