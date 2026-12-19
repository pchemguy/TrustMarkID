"""Generate the ten marked sets and record all seven reads per source."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import multiprocessing as mp
import os
import platform
import random
import string
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import distribution, version
from pathlib import Path
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from PIL.Image import Image as PillowImage
    from torch import Tensor

ROOT = Path.cwd()
sys.path[:0] = [str(ROOT / "tmid/src"), str(ROOT / "tools")]
import generate_unmarked as generator  # noqa: E402
from tmid.codec import EncodingPlan, Identifier, Scheme, plan  # noqa: E402
from tmid.model_p import ModelP  # noqa: E402
from tmid.operations import _classify  # noqa: E402

PIN = "4c60b9fdb4125fca3001f0803e6890a6b55371ac"
FAMILIES = ("rings", "shapes", "text", "texture")
QUALITIES = (0, 75, 50, 30, 20, 10, 5)
RUNS = 10
PER_SCHEME = 256
ID_SEED = 24000037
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
    "raw_bits",
    "observed_payload",
    "file_sha256",
)


def base(run: int, mode: int) -> int:
    return 24_000_000 + run * 10_000 + mode * PER_SCHEME


def identifier(rng: random.Random, mode: int, slot: int) -> str:
    # Same type rotation and text lengths as the 256-source experiment.
    if slot == 0:
        return "".join(rng.choices(string.ascii_uppercase, k=(6, 9, 12, 14)[mode]))
    if slot == 1:
        width = (5, 8, 9, 10)[mode]
        return "A" + "".join(rng.choices(string.digits, k=width))
    if slot == 3 and mode == 0:
        return str(rng.randrange(1 << 36))
    if slot == 3 and mode == 2:
        return str(rng.randrange(1 << 36, 1 << 64))
    width = (3, 7, 8, 9)[mode] if slot == 2 else (6 if mode == 1 else 9)
    return "x" + "".join(rng.choices(string.digits, k=width))


def schedule() -> dict[int, EncodingPlan]:
    rng = random.Random(ID_SEED)
    used = set()
    items = {}
    for run in range(1, RUNS + 1):
        for mode, scheme in enumerate(Scheme):
            for index in range(PER_SCHEME):
                slot = (index // 4) % 4
                value = identifier(rng, mode, slot)
                while value in used:
                    value = identifier(rng, mode, slot)
                used.add(value)
                entry = plan(value, case_sensitive=True)
                if entry.scheme != scheme or str(entry.identifier.value) != value:
                    raise ValueError((value, scheme))
                items[base(run, mode) + index] = entry
    return items


def save(image: PillowImage, quality: int) -> bytes:
    with io.BytesIO() as stream:
        if quality:
            image.save(stream, "JPEG", quality=quality, subsampling=2)
        else:
            image.save(stream, "PNG", compress_level=1)
        return stream.getvalue()


def measure(
    model: ModelP, encoded: bytes, expected: EncodingPlan, raw: list[str]
) -> tuple[Any, ...]:
    from PIL import Image

    with io.BytesIO(encoded) as stream, Image.open(stream) as image:
        detection, stats = model.decode_with_stats(image)
    if len(raw) != 1 or len(raw[0]) != 100:
        raise ValueError("expected one model output with 100 decisions")
    result = _classify(detection)
    kind = observed = ""
    if isinstance(result, Identifier):
        match = (
            result == expected.identifier
            and detection.scheme == expected.scheme
            and detection.bits == expected.bits
        )
        if match != (result == expected.identifier):
            raise ValueError("identifier equality and payload equality disagree")
        status = "correct" if match else "wrong-id"
        kind = result.kind.name
        observed = json.dumps(str(result.value))
    else:
        status = result.value
    return (
        status,
        detection.scheme.name if detection.detected and detection.scheme else "",
        kind,
        observed,
        stats.mean_abs_logit,
        stats.p10_abs_logit,
        stats.schema_min_abs_logit,
        stats.corrected_bits,
        stats.correction_capacity,
        stats.reencoding_distance,
        raw.pop(),
        detection.bits if detection.detected else "",
        hashlib.sha256(encoded).hexdigest(),
    )


def worker(output: Path, mode: int, part: int, threads: int) -> None:
    import torch

    torch.set_num_threads(threads)
    torch.set_num_interop_threads(1)
    torch.manual_seed(37)
    scheme = tuple(Scheme)[mode]
    model = ModelP(scheme=scheme)
    if model._model.decoder.device.type != "cpu":
        raise RuntimeError("use CPU for this protocol")
    items = schedule()
    raw: list[str] = []

    def capture(module: object, inputs: object, scores: Tensor) -> None:
        raw.append(
            "".join("1" if x > 0 else "0" for x in scores.detach().cpu().tolist()[0])
        )

    start = time.monotonic()
    with model._model.decoder.decoder.register_forward_hook(capture):
        for run in range(1, RUNS + 1):
            generator.SEED = base(run, mode)
            folder = output / f"run-{run:02}"
            name = folder / f"{scheme.name}.{part}.part"
            first = part * (PER_SCHEME // 2)
            with name.open("x", encoding="ascii", newline="") as dst:
                writer = csv.writer(dst, lineterminator="\n")
                for index in range(first, first + PER_SCHEME // 2):
                    seed = generator.SEED + index
                    item = items[seed]
                    with generator.make_source(index) as cover:
                        marked = model.encode(cover, item.bits, strength=1.5)
                    with marked:
                        for quality in QUALITIES:
                            data = save(marked, quality)
                            writer.writerow(
                                (
                                    seed,
                                    FAMILIES[index % 4],
                                    f"JPEG-{quality}" if quality else "PNG",
                                    scheme.name,
                                    item.identifier.kind.name,
                                    str(item.identifier.value),
                                    *measure(model, data, item, raw),
                                )
                            )
                    if (index + 1) % 16 == 0:
                        dst.flush()
                        print(
                            run,
                            scheme.name,
                            part,
                            index - first + 1,
                            round(time.monotonic() - start, 1),
                            flush=True,
                        )
            name.rename(name.with_suffix(".done"))


def collect(output: Path) -> None:
    for run in range(1, RUNS + 1):
        folder = output / f"run-{run:02}"
        for scheme in Scheme:
            parts = [folder / f"{scheme.name}.{part}.done" for part in range(2)]
            with (folder / f"{scheme.name}.csv").open("xb") as dst:
                dst.write((",".join(HEADER) + "\n").encode())
                for file in parts:
                    body = file.read_bytes()
                    if body.count(b"\n") != PER_SCHEME * len(QUALITIES) // 2:
                        raise ValueError(file)
                    dst.write(body)
            for file in parts:
                file.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="a new directory")
    parser.add_argument("--workers", type=int, choices=range(1, 9), default=8)
    parser.add_argument("--threads", type=int, default=1)
    args = parser.parse_args()
    package = distribution("trustmark")
    source = json.loads(package.read_text("direct_url.json") or "{}")
    if source.get("vcs_info", {}).get("commit_id") != PIN or args.threads < 1:
        parser.error("use the pinned Adobe Git revision and at least one thread")
    for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[key] = str(args.threads)
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    schedule()
    # Populate Adobe's local model cache before starting multiple readers.
    model = ModelP(scheme=Scheme.BCH_SUPER)
    if model._model.decoder.device.type != "cpu":
        raise RuntimeError("CPU required")
    del model
    models = Path(package.locate_file("trustmark/models"))
    files = [
        models / name
        for name in ("encoder_P.ckpt", "decoder_P.ckpt", "trustmark_P.yaml")
    ]
    files.extend(
        [
            ROOT / "tools/generate_unmarked.py",
            generator.RESOURCES / "DejaVuSansMono.ttf",
        ]
    )
    meta = {
        "python": platform.python_version(),
        "device": "cpu",
        "packages": {
            p: version(p)
            for p in ("torch", "torchvision", "trustmark", "Pillow", "numpy")
        },
        "adobe_commit": PIN,
        "workers": args.workers,
        "threads": args.threads,
        "sha256": {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in files},
    }
    output = args.output
    output.mkdir()
    (output / "environment.json").write_text(
        json.dumps(meta, indent=2) + "\n", encoding="ascii"
    )
    for run in range(1, RUNS + 1):
        (output / f"run-{run:02}").mkdir()
    with ProcessPoolExecutor(args.workers, mp_context=mp.get_context("spawn")) as pool:
        futures = [
            pool.submit(worker, output, mode, part, args.threads)
            for mode in range(4)
            for part in range(2)
        ]
        for future in futures:
            future.result()
    collect(output)


if __name__ == "__main__":
    main()
