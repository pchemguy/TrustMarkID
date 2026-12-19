"""Run clean TrustMarkID control generations and independent false-positive scans."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.metadata as md
import json
import multiprocessing
import os
import platform
import struct
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

N = 1024
FORMATS = {"png": "PNG", "jpg": "JPEG"}
FAMILIES = ("rings", "shapes", "text", "texture")
SCHEMES = ("BCH_SUPER", "BCH_5", "BCH_4", "BCH_3")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_records(path, rows):
    with path.open("x", encoding="ascii", newline="\n") as handle:
        for row in rows:
            print(
                json.dumps(row, ensure_ascii=True, separators=(",", ":")), file=handle
            )


def write_csv(path, rows):
    with path.open("w", encoding="ascii", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def generate(repo, folder, group):
    command = [sys.executable, str(repo / "tools" / "generate_unmarked.py")]
    if len(group) < N:
        for i in group:
            command.extend(("--source", str(i)))
    result = subprocess.run(command, cwd=folder, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)
    return result.stdout


def scan(repo, folder, group, slot, threads):
    # A fresh spawned interpreter and a fresh model for every shard in every run.
    sys.path.insert(0, str(repo / "tmid" / "src"))
    import torch
    from tmid import model_p
    from tmid.codec import PayloadError, unpack
    from tmid.images import load
    from tmid.operations import Identifier, InspectionStatus, _classify
    from trustmark.datalayer import DataLayer

    if Path(model_p.__file__).resolve() != repo / "tmid/src/tmid/model_p.py":
        raise RuntimeError("unexpected TrustMarkID import")
    torch.set_num_threads(threads)
    torch.set_num_interop_threads(1)
    model = model_p.ModelP()
    if model._model.decoder.device.type != "cpu":
        raise RuntimeError("use CPU for this protocol")
    scores = []
    encoders = {}
    captures = model._model.decoder.decoder.register_forward_hook(
        lambda module, inputs, output: scores.append(output.detach().cpu().tolist()[0])
    )
    result = folder / f"part-{slot}.jsonl"
    with result.open("x", encoding="ascii", newline="\n") as out:
        for i in group:
            for ext, fmt in FORMATS.items():
                f = folder / "samples" / f"{i:04d}.{ext}"
                with load(f) as image:
                    pixel_hash = sha(image.tobytes())
                    detected, stats = model.decode_with_stats(image)
                if len(scores) != 1 or len(scores[0]) != 100:
                    raise RuntimeError("expected one packet per file")
                values = scores.pop()
                bits = "".join("1" if s > 0 else "0" for s in values)
                read = _classify(detected)
                ok = isinstance(read, Identifier)
                status = "compatible" if ok else read.value
                if detected.detected != (read is not InspectionStatus.NOT_DETECTED):
                    raise RuntimeError("classification inconsistent with detection")
                why = None
                reencoded = None
                distance = None
                selector_match = None
                payload = detected.bits if detected.detected else None
                scheme = detected.scheme.name if detected.detected else None
                if detected.detected:
                    code = int(bits[-2:], 2)
                    if scheme != SCHEMES[code]:
                        raise RuntimeError("unexpected ECC selector")
                    selector_match = bits[-2:] == payload[:2]
                    if not ok:
                        # Preserve the exact reason from the same codec used by _classify.
                        try:
                            unpack(payload, detected.scheme)
                        except PayloadError as exc:
                            why = str(exc)
                        else:
                            raise RuntimeError("missing rejection reason")
                    # Diagnostic only. Re-encode candidate bits, never modify any image.
                    if code not in encoders:
                        encoders[code] = DataLayer(
                            100, encoding_mode=code, verbose=False
                        )
                    packet = encoders[code].encode_binary([payload])[0]
                    reencoded = "".join(str(int(b)) for b in packet)
                    if len(reencoded) != 100 or not reencoded.startswith(payload):
                        raise RuntimeError("unexpected packet layout")
                    distance = sum(a != b for a, b in zip(bits[:96], reencoded[:96]))
                row = dict(
                    file=f.name,
                    source=i,
                    family=FAMILIES[i % 4],
                    format=fmt,
                    file_sha256=sha(f.read_bytes()),
                    pixel_sha256=pixel_hash,
                    logits_sha256=sha(struct.pack("<100f", *values)),
                    raw_bits=bits,
                    adobe=detected.detected,
                    status=status,
                    scheme=scheme,
                    payload=payload,
                    selector_match=selector_match,
                    reason=why,
                    identifier=str(read.value) if ok else None,
                    kind=read.kind.name if ok else None,
                    **asdict(stats),
                    reencoded=reencoded,
                    protected_distance=distance,
                )
                print(
                    json.dumps(row, ensure_ascii=True, separators=(",", ":")), file=out
                )
            if (i + 1) % 32 == 0:
                out.flush()
    captures.remove()
    return result, os.getpid()


def summarize(rows, run, fmt):
    part = [r for r in rows if fmt == "Total" or r["format"] == fmt]
    a = [r for r in part if r["adobe"]]
    b = [r for r in a if r["status"] == "compatible"]
    return dict(
        run=run,
        format=fmt,
        images=len(part),
        adobe=len(a),
        incompatible=len(a) - len(b),
        accepted=len(b),
        adobe_percent=round(100 * len(a) / len(part), 8),
        accepted_percent=round(100 * len(b) / len(part), 8),
        detected_sources=len({r["source"] for r in a}),
        accepted_sources=len({r["source"] for r in b}),
    )


def execute(repo, output, repeats, workers, threads):
    if not (repo / "tools/generate_unmarked.py").is_file():
        raise ValueError("--repo must point to the TrustMarkID checkout")
    output.mkdir(parents=True, exist_ok=False)
    groups = [range(N * j // workers, N * (j + 1) // workers) for j in range(workers)]
    for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[key] = str(threads)
    os.environ.update(
        CUDA_VISIBLE_DEVICES="", OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1"
    )
    reference = repo / "tools/unmarked/reference.csv"
    with reference.open(encoding="ascii", newline="") as f:
        refs = {r["filename"]: r for r in csv.DictReader(f)}
    if len(refs) != 2 * N:
        raise ValueError("unexpected reference table")
    versions = {
        p: md.version(p)
        for p in ("trustmark", "torch", "torchvision", "numpy", "Pillow", "lightning")
    }
    model_dir = Path(md.distribution("trustmark").locate_file("trustmark/models"))
    config = dict(
        runs=repeats,
        workers=workers,
        threads_per_worker=threads,
        cpu=platform.machine(),
        system=platform.system(),
        python=platform.python_version(),
        packages=versions,
        model="P",
        binary=True,
        ecc=True,
        repo_commit=subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=repo, text=True
        ).strip(),
        runner_sha256=sha(Path(__file__).read_bytes()),
        inputs={
            f: sha((repo / f).read_bytes())
            for f in (
                "tools/generate_unmarked.py",
                "tools/unmarked/DejaVuSansMono.ttf",
                "tools/unmarked/reference.csv",
                "tmid/src/tmid/codec.py",
                "tmid/src/tmid/model_p.py",
                "tmid/src/tmid/operations.py",
                "tmid/src/tmid/images.py",
            )
        },
    )
    (output / "environment.json").write_text(
        json.dumps(config, indent=2) + "\n", encoding="ascii"
    )
    tables, checks = [], []
    for n in range(1, repeats + 1):
        folder = output / f"run-{n:02d}"
        folder.mkdir()
        start = time.perf_counter()
        started = datetime.now(timezone.utc).isoformat(timespec="seconds")
        print(f"Run {n:02d} / {repeats} | generating in new {folder.name}", flush=True)
        with ThreadPoolExecutor(workers) as tasks:
            jobs = [tasks.submit(generate, repo, folder, group) for group in groups]
            logs = [job.result() for job in jobs]
        (folder / "generation.log").write_text("".join(logs), encoding="utf8")
        if {f.name for f in (folder / "samples").iterdir()} != refs.keys():
            raise RuntimeError("incomplete generation")
        middle = time.perf_counter()
        print(
            f"Run {n:02d} | verified {2 * N} files in {middle - start:.1f}s | decoding",
            flush=True,
        )
        with ProcessPoolExecutor(
            workers, mp_context=multiprocessing.get_context("spawn")
        ) as pool:
            jobs = [
                pool.submit(scan, repo, folder, group, j, threads)
                for j, group in enumerate(groups)
            ]
            parts = [job.result() for job in jobs]
        rows = []
        for f, _ in parts:
            rows.extend(map(json.loads, f.read_text(encoding="ascii").splitlines()))
        if len(rows) != 2 * N or {r["file"] for r in rows} != refs.keys():
            raise RuntimeError("duplicate or missing readings")
        for r in rows:
            if any(
                r[field] != refs[r["file"]][field]
                for field in ("file_sha256", "pixel_sha256")
            ):
                raise RuntimeError(f"image changed after generation: {r['file']}")
        datafile = folder / "readings.jsonl"
        write_records(datafile, rows)
        write_records(folder / "detections.jsonl", (r for r in rows if r["adobe"]))
        for f, _ in parts:
            f.unlink()
        tables.extend(summarize(rows, n, fmt) for fmt in ("PNG", "JPEG", "Total"))
        ended = time.perf_counter()
        checks.append(
            dict(
                run=n,
                started_utc=started,
                generator_seconds=round(middle - start, 3),
                scan_seconds=round(ended - middle, 3),
                total_seconds=round(ended - start, 3),
                worker_pids=" ".join(str(pid) for _, pid in parts),
                readings_sha256=sha(datafile.read_bytes()),
                detections_sha256=sha((folder / "detections.jsonl").read_bytes()),
                unique_outputs=len({r["file_sha256"] for r in rows}),
            )
        )
        write_csv(output / "summary.csv", tables)
        write_csv(output / "checks.csv", checks)
        if n == 1:
            config["model_files"] = {
                f: sha((model_dir / f).read_bytes())
                for f in ("decoder_P.ckpt", "encoder_P.ckpt", "trustmark_P.yaml")
            }
            (output / "environment.json").write_text(
                json.dumps(config, indent=2) + "\n", encoding="ascii"
            )
        print(
            f"Run {n:02d} | {ended - start:.1f}s | Adobe / compatible "
            + " ".join(
                f"{r['format']} {r['adobe']}/{r['accepted']}" for r in tables[-3:]
            )
            + f" | read logs identical to first: {checks[-1]['readings_sha256'] == checks[0]['readings_sha256']}",
            flush=True,
        )
    print(
        "Distinct reading logs:",
        len({r["readings_sha256"] for r in checks}),
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new, nonexistent results directory")
    parser.add_argument(
        "--repo", type=Path, default=Path.cwd(), help="TrustMarkID repository root"
    )
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--threads", type=int, default=2)
    args = parser.parse_args()
    if args.runs < 1 or not 1 <= args.workers <= N or args.threads < 1:
        parser.error("use positive counts and at most 1024 workers")
    execute(
        args.repo.resolve(),
        args.output.resolve(),
        args.runs,
        args.workers,
        args.threads,
    )


if __name__ == "__main__":
    main()
