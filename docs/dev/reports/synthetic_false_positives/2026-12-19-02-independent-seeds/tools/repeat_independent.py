"""Generate and scan disjoint batches of unmarked images with the fixed-seed reader."""

from __future__ import annotations

import argparse
import csv
import importlib.metadata as md
import json
import multiprocessing
import os
import platform
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

# Use exactly the scanner and per-format summaries from the companion experiment.
FIXED = Path(__file__).resolve().parents[2] / "2026-12-19-01-fixed-seed"
sys.path.insert(0, str(FIXED / "tools"))
from repeat_unmarked import (  # noqa: E402
    N,
    FORMATS,
    scan,
    sha,
    summarize,
    write_csv,
    write_records,
)


def generate(repo, dest, group, base):
    """Run the repository's renderer and encoders in a new process with a new base."""
    sys.path.insert(0, str(repo / "tools"))
    import generate_unmarked as generator
    from PIL import Image

    if Path(generator.__file__).resolve() != repo / "tools/generate_unmarked.py":
        raise RuntimeError("unexpected generator")
    generator.SEED = base
    manifest = {}
    for i in group:
        for f in generator.write_pair(i, dest):
            with Image.open(f) as image:
                if image.size != (512, 512) or image.format != FORMATS[f.suffix[1:]]:
                    raise RuntimeError(f"unexpected image: {f}")
                manifest[f.name] = (
                    sha(f.read_bytes()),
                    sha(image.convert("RGB").tobytes()),
                )
    return manifest


def execute(repo, output, repeats, workers, threads, first, step):
    if step < N:
        raise ValueError("seed ranges overlap")
    fixed = json.loads((FIXED / "runs/environment.json").read_text())
    reader = FIXED / "tools/repeat_unmarked.py"
    if sha(reader.read_bytes()) != fixed["runner_sha256"]:
        raise RuntimeError("fixed-seed reader does not match its recorded digest")
    ref_path = repo / "tools/unmarked/reference.csv"
    with ref_path.open(encoding="ascii", newline="") as file:
        refs = {r["filename"]: r for r in csv.DictReader(file)}
    if len(refs) != 2 * N:
        raise ValueError("invalid reference inventory")
    seen_files = {r["file_sha256"] for r in refs.values()}
    seen_rgb = {r["pixel_sha256"] for r in refs.values()}
    os.environ.update(
        OMP_NUM_THREADS=str(threads),
        MKL_NUM_THREADS=str(threads),
        OPENBLAS_NUM_THREADS="1",
        CUDA_VISIBLE_DEVICES="",
        PYTHONDONTWRITEBYTECODE="1",
    )
    model_dir = Path(md.distribution("trustmark").locate_file("trustmark/models"))
    config = dict(
        runs=repeats,
        workers=workers,
        threads_per_worker=threads,
        first_seed=first,
        seed_step=step,
        sources_per_run=N,
        model="P",
        binary=True,
        ecc=True,
        cpu=platform.machine(),
        system=platform.system(),
        python=platform.python_version(),
        packages={key: md.version(key) for key in fixed["packages"]},
        repo_commit=subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=repo, text=True
        ).strip(),
        runner_sha256=sha(Path(__file__).read_bytes()),
        reader_sha256=sha(reader.read_bytes()),
        inputs={f: sha((repo / f).read_bytes()) for f in fixed["inputs"]},
        model_files={
            f: sha((model_dir / f).read_bytes()) for f in fixed["model_files"]
        },
    )
    for key in ("inputs", "model_files", "packages"):
        if config[key] != fixed[key]:
            raise RuntimeError(f"expected the fixed-seed experiment's {key}")
    output.mkdir(parents=True, exist_ok=False)
    (output / "environment.json").write_text(
        json.dumps(config, indent=2) + "\n", encoding="ascii"
    )
    ctx = multiprocessing.get_context("spawn")
    groups = [range(N * j // workers, N * (j + 1) // workers) for j in range(workers)]
    summary, checks = [], []
    for run in range(1, repeats + 1):
        base = first + (run - 1) * step
        folder = output / f"run-{run:02d}"
        dest = folder / "samples"
        dest.mkdir(parents=True)
        start = time.perf_counter()
        started = datetime.now(timezone.utc).isoformat(timespec="seconds")
        print(
            f"Run {run:02d} / {repeats} | seeds {base}..{base + N - 1} | generating in {folder.name}",
            flush=True,
        )
        with ProcessPoolExecutor(workers, mp_context=ctx) as pool:
            jobs = [pool.submit(generate, repo, dest, group, base) for group in groups]
            hashes = {name: v for job in jobs for name, v in job.result().items()}
        if (
            set(hashes) != refs.keys()
            or {x.name for x in dest.iterdir()} != refs.keys()
        ):
            raise RuntimeError("incomplete generation")
        files = {v[0] for v in hashes.values()}
        rgb = {v[1] for v in hashes.values()}
        if (
            len(files) != N * 2
            or len(rgb) != N * 2
            or files & seen_files
            or rgb & seen_rgb
        ):
            raise RuntimeError("a generated file or decoded RGB image is duplicated")
        seen_files.update(files)
        seen_rgb.update(rgb)
        log = f"Source seeds {base} through {base + N - 1}\nGenerated {N} source pairs\n{len(files)} distinct files and {len(rgb)} distinct RGB images\nNo duplicates within this run, earlier runs or fixed-seed controls.\n"
        (folder / "generation.log").write_text(log, encoding="ascii")
        middle = time.perf_counter()
        print(
            f"Run {run:02d} | {len(files)} distinct files in {middle - start:.1f}s | decoding",
            flush=True,
        )
        with ProcessPoolExecutor(workers, mp_context=ctx) as pool:
            tasks = [
                pool.submit(scan, repo, folder, group, j, threads)
                for j, group in enumerate(groups)
            ]
            parts = [task.result() for task in tasks]
        rows = [
            json.loads(line)
            for f, _ in parts
            for line in f.read_text(encoding="ascii").splitlines()
        ]
        if len(rows) != N * 2 or {r["file"] for r in rows} != refs.keys():
            raise RuntimeError("missing or repeated readings")
        for r in rows:
            if (r["file_sha256"], r["pixel_sha256"]) != hashes[r["file"]]:
                raise RuntimeError(
                    f"image changed between generation and inference: {r['file']}"
                )
            r.update(run=run, seed=base + r["source"])
        data = folder / "readings.jsonl"
        det = folder / "detections.jsonl"
        write_records(data, rows)
        write_records(det, (r for r in rows if r["adobe"]))
        for f, _ in parts:
            f.unlink()
        summary.extend(
            dict(**summarize(rows, run, fmt), base_seed=base)
            for fmt in ("PNG", "JPEG", "Total")
        )
        end = time.perf_counter()
        checks.append(
            dict(
                run=run,
                base_seed=base,
                last_seed=base + N - 1,
                started_utc=started,
                generator_seconds=round(middle - start, 3),
                scan_seconds=round(end - middle, 3),
                total_seconds=round(end - start, 3),
                worker_pids=" ".join(str(p) for _, p in parts),
                readings_sha256=sha(data.read_bytes()),
                detections_sha256=sha(det.read_bytes()),
                unique_outputs=len(files),
                unique_pixels=len(rgb),
            )
        )
        write_csv(output / "summary.csv", summary)
        write_csv(output / "checks.csv", checks)
        print(
            f"Run {run:02d} | {end - start:.1f}s | Adobe / accepted "
            + " ".join(
                f"{r['format']} {r['adobe']}/{r['accepted']}" for r in summary[-3:]
            ),
            flush=True,
        )
    print(
        f"Completed {repeats} runs, {N * repeats} sources, {2 * N * repeats} distinct files.",
        flush=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new, nonexistent results directory")
    parser.add_argument(
        "--repo", type=Path, default=Path.cwd(), help="TrustMarkID checkout"
    )
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--first-seed", type=int, default=21010000)
    parser.add_argument("--seed-step", type=int, default=10000)
    args = parser.parse_args()
    if (
        args.runs < 1
        or not 1 <= args.workers <= N
        or args.threads < 1
        or args.first_seed < 0
        or args.seed_step < N
    ):
        parser.error(
            "use positive counts, up to 1024 workers, and disjoint nonnegative seeds"
        )
    execute(
        args.repo.resolve(),
        args.output.resolve(),
        args.runs,
        args.workers,
        args.threads,
        args.first_seed,
        args.seed_step,
    )
