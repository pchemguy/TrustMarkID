"""Re-read accepted images through the tmid read --stats CLI with a new model per call."""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import sys
from pathlib import Path

from audit_independent import STATS, check, digest, lines, read_table


def recheck(root: Path, repo: Path, output: Path) -> None:
    cfg = json.loads((root / "environment.json").read_text())
    threads = str(cfg["threads_per_worker"])
    os.environ.update(
        CUDA_VISIBLE_DEVICES="",
        OMP_NUM_THREADS=threads,
        MKL_NUM_THREADS=threads,
        OPENBLAS_NUM_THREADS="1",
    )
    sys.path.insert(0, str(repo / "tmid/src"))
    import torch

    from tmid import cli

    check(Path(cli.__file__).resolve() == repo / "tmid/src/tmid/cli.py", "wrong CLI")
    torch.set_num_threads(int(threads))
    torch.set_num_interop_threads(1)
    ledger = read_table(root / "checks.csv")
    check(len(ledger) == cfg["runs"], "wait for all runs to finish")
    count = 0
    with output.open("x", encoding="ascii", newline="\n") as log:
        for batch in ledger:
            folder = root / f"run-{int(batch['run']):02d}"
            records = folder / "detections.jsonl"
            check(digest(records) == batch["detections_sha256"], records)
            for r in lines(records):
                if r["status"] != "compatible":
                    continue
                f = folder / "samples" / r["file"]
                check(digest(f) == r["file_sha256"], f)
                expected = dict(
                    status="compatible",
                    scheme=r["scheme"],
                    identifier=r["identifier"],
                    encoding=r["kind"],
                    stats={key: r[key] for key in STATS},
                )
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    status = cli.main(["read", "--stats", str(f)])
                observed = json.loads(buf.getvalue())
                check(status == 0 and observed == expected, f)
                merged = dict(
                    run=r["run"],
                    file=r["file"],
                    seed=r["seed"],
                    exit_code=status,
                    output=observed,
                )
                print(json.dumps(merged, ensure_ascii=True), file=log, flush=True)
                count += 1
    print(
        f"Verified {count} accepted identifiers, types, schemes and all six statistics through the CLI."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--out", type=Path, required=True, help="new JSONL file")
    args = parser.parse_args()
    recheck(args.runs, args.repo.resolve(), args.out)
