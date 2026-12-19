"""Audit the independent-seed controls offline and export the full payload catalog."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

FIXED = Path(__file__).resolve().parents[2] / "2026-12-19-01-fixed-seed"
sys.path.insert(0, str(FIXED / "tools"))
from audit_runs import STATS, catalog, check, digest, lines, read_table  # noqa: E402

FAMILIES = ("rings", "shapes", "text", "texture")
SCHEMES = (("BCH_SUPER", 40, 8), ("BCH_5", 61, 5), ("BCH_4", 68, 4), ("BCH_3", 75, 3))
FORMATS = ("PNG", "JPEG", "Total")


def export(
    path: Path, rows: list[dict[str, Any]], columns: list[str] | None = None
) -> None:
    with path.open("w", encoding="ascii", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def counts(rows: list[dict[str, Any]]) -> dict[str, int | float]:
    detections = [r for r in rows if r["adobe"]]
    accepted = [r for r in detections if r["status"] == "compatible"]
    return dict(
        images=len(rows),
        adobe=len(detections),
        incompatible=len(detections) - len(accepted),
        accepted=len(accepted),
        adobe_percent=round(100 * len(detections) / len(rows), 8),
        accepted_percent=round(100 * len(accepted) / len(rows), 8),
        detected_sources=len({r["seed"] for r in detections}),
        accepted_sources=len({r["seed"] for r in accepted}),
    )


def check_packet(r: dict[str, Any], where: Path) -> None:
    raw = r["raw_bits"]
    check(len(raw) == 100 and set(raw) <= set("01"), where)
    check(r["status"] in ("not-detected", "compatible", "incompatible"), where)
    check(r["adobe"] == (r["status"] != "not-detected"), where)
    check((r["status"] == "incompatible") == bool(r["reason"]), where)
    check(
        (r["status"] == "compatible")
        == (r["identifier"] is not None)
        == (r["kind"] is not None),
        where,
    )
    check(all(math.isfinite(r[s]) and r[s] >= 0 for s in STATS[:3]), where)
    if not r["adobe"]:
        check(
            all(
                r[k] is None
                for k in (
                    *STATS[3:],
                    "scheme",
                    "payload",
                    "selector_match",
                    "reencoded",
                    "protected_distance",
                )
            ),
            where,
        )
        return
    scheme, width, capacity = SCHEMES[int(raw[-2:], 2)]
    payload = r["payload"]
    recoded = r["reencoded"]
    check(r["scheme"] == scheme and len(payload) == width, where)
    check(
        len(recoded) == 100
        and set(recoded) <= set("01")
        and recoded.startswith(payload),
        where,
    )
    check(recoded[-2:] == raw[-2:], where)
    check(
        r["selector_match"]
        == (payload[:2] == raw[-2:])
        == (r["reason"] != "ECC scheme selector mismatch"),
        where,
    )
    check(
        r["correction_capacity"] == capacity and 0 <= r["corrected_bits"] <= capacity,
        where,
    )
    check(r["ecc_utilization"] == r["corrected_bits"] / capacity, where)
    check(
        r["protected_distance"]
        == sum(a != b for a, b in zip(raw[:96], recoded[:96], strict=True)),
        where,
    )


def candidate(r: dict[str, Any]) -> dict[str, Any]:
    fields = catalog(r)
    # Keep a leading spreadsheet formula marker inert. JSON retains the exact ID.
    value = fields["identifier_escaped"].replace(" ", r"\x20")
    fields["identifier_escaped"] = value
    if value.startswith(("=", "+", "-", "@")):
        fields["identifier_escaped"] = f"\\x{ord(value[0]):02X}" + value[1:]
    return dict(run=r["run"], seed=r["seed"], **fields)


def audit(root: Path, out: Path, verify_images: bool, compare: Path | None) -> None:
    config = json.loads((root / "environment.json").read_text())
    fixed_cfg = json.loads((FIXED / "runs/environment.json").read_text())
    for key in ("inputs", "packages", "model_files", "model", "binary", "ecc"):
        check(config[key] == fixed_cfg[key], key)
    check(
        config["reader_sha256"] == digest(FIXED / "tools/repeat_unmarked.py"),
        "shared reader changed",
    )
    check(
        config["runner_sha256"]
        == digest(Path(__file__).with_name("repeat_independent.py")),
        "runner changed",
    )
    fixed = lines(FIXED / "runs/run-01/readings.jsonl")
    check(
        digest(FIXED / "runs/run-01/readings.jsonl")
        == read_table(FIXED / "runs/checks.csv")[0]["readings_sha256"],
        "fixed baseline",
    )
    fixed_files = {r["file_sha256"] for r in fixed}
    fixed_rgb = {r["pixel_sha256"] for r in fixed}
    reference_seeds = set(range(20261219, 20261219 + 1024))
    checks = read_table(root / "checks.csv")
    summary = read_table(root / "summary.csv")
    n = config["runs"]
    check(
        len(checks) == n
        and len(summary) == n * 3
        and config["sources_per_run"] == 1024,
        "incomplete experiment",
    )
    filenames = {f"{i:04d}.{ext}" for i in range(1024) for ext in ("png", "jpg")}
    seen_files, seen_rgb, identities = set(), set(), set()
    by_seed = defaultdict(list)
    rows, comparisons = [], []
    for run, log in enumerate(checks, 1):
        folder = root / f"run-{run:02d}"
        base = config["first_seed"] + (run - 1) * config["seed_step"]
        check(
            int(log["run"]) == run
            and int(log["base_seed"]) == base
            and int(log["last_seed"]) == base + 1023,
            folder,
        )
        check(len(set(log["worker_pids"].split())) == config["workers"], folder)
        check(int(log["unique_outputs"]) == int(log["unique_pixels"]) == 2048, folder)
        for k in ("readings", "detections"):
            check(digest(folder / f"{k}.jsonl") == log[k + "_sha256"], folder)
        data = lines(folder / "readings.jsonl")
        check(len(data) == 2048 and {r["file"] for r in data} == filenames, folder)
        check(
            [r for r in data if r["adobe"]] == lines(folder / "detections.jsonl"),
            folder,
        )
        if verify_images:
            check({f.name for f in (folder / "samples").iterdir()} == filenames, folder)
        for r in data:
            path = folder / "samples" / r["file"]
            i = int(path.stem)
            check(r["run"] == run and r["source"] == i and r["seed"] == base + i, path)
            check(
                r["family"] == FAMILIES[i % 4]
                and r["format"] == ("PNG" if path.suffix == ".png" else "JPEG"),
                path,
            )
            for k in ("file_sha256", "pixel_sha256", "logits_sha256"):
                check(len(r[k]) == 64 and set(r[k]) <= set("0123456789abcdef"), path)
            check(
                r["file_sha256"] not in seen_files
                and r["pixel_sha256"] not in seen_rgb,
                path,
            )
            seen_files.add(r["file_sha256"])
            seen_rgb.add(r["pixel_sha256"])
            by_seed[r["seed"]].append(r)
            check_packet(r, path)
            if verify_images:
                check(not path.is_symlink() and digest(path) == r["file_sha256"], path)
                stat = path.stat()
                ident = stat.st_dev, stat.st_ino
                check(ident not in identities, path)
                identities.add(ident)
        rows.extend(data)
        for offset, fmt in enumerate(FORMATS):
            stored = summary[(run - 1) * 3 + offset]
            expected = dict(
                run=run,
                format=fmt,
                base_seed=base,
                **counts([r for r in data if fmt == "Total" or r["format"] == fmt]),
            )
            check(stored == {k: str(v) for k, v in expected.items()}, (folder, fmt))
        if compare:
            ref = compare / folder.name / "readings.jsonl"
            earlier = {r["file"]: r for r in lines(ref)}
            check(set(earlier) == filenames, ref)
            for r in data:
                old = earlier[r["file"]]
                changes = [
                    k
                    for k in sorted(set(old) | set(r))
                    if k not in old or k not in r or r[k] != old[k]
                ]
                if changes:
                    comparisons.append(dict(run=run, file=r["file"], fields=changes))

    check(
        len(by_seed) == n * 1024 and not reference_seeds.intersection(by_seed),
        "seed overlap",
    )
    check(
        not (fixed_files & seen_files or fixed_rgb & seen_rgb),
        "overlap with reference samples",
    )
    check(
        all(
            len(pair) == 2 and {r["format"] for r in pair} == {"PNG", "JPEG"}
            for pair in by_seed.values()
        ),
        "pairing",
    )
    out.mkdir(parents=True, exist_ok=True)
    positives = [r for r in rows if r["adobe"]]
    ok = [r for r in positives if r["status"] == "compatible"]
    book = [candidate(r) for r in positives]
    export(out / "payloads.csv", book)
    export(
        out / "accepted.csv",
        [r for r in book if r["status"] == "compatible"],
        list(book[0]),
    )
    export(
        out / "formats.csv",
        [
            dict(
                format=fmt,
                **counts([r for r in rows if fmt == "Total" or r["format"] == fmt]),
            )
            for fmt in FORMATS
        ],
    )
    export(
        out / "families.csv",
        [
            dict(family=fam, **counts([r for r in rows if r["family"] == fam]))
            for fam in FAMILIES
        ],
    )
    reasons = Counter((r["reason"] or "accepted", r["format"]) for r in positives)
    groups = []
    for reason in sorted({k[0] for k in reasons}):
        png, jpg = (reasons[reason, fmt] for fmt in FORMATS[:2])
        groups.append(dict(decision=reason, PNG=png, JPEG=jpg, total=png + jpg))
    export(out / "decisions.csv", groups)
    groups = []
    for scheme, _, _ in SCHEMES:
        subset = [r for r in positives if r["scheme"] == scheme]
        accepted = sum(r["status"] == "compatible" for r in subset)
        groups.append(
            dict(
                scheme=scheme,
                adobe=len(subset),
                incompatible=len(subset) - accepted,
                accepted=accepted,
                full_ecc=sum(r["ecc_utilization"] == 1 for r in subset),
                distance_mismatches=sum(
                    r["protected_distance"] != r["corrected_bits"] for r in subset
                ),
            )
        )
    export(out / "schemes.csv", groups)
    paired = []
    for stage, part in (("detected", positives), ("accepted", ok)):
        seeds = {
            fmt: {r["seed"] for r in part if r["format"] == fmt} for fmt in FORMATS[:2]
        }
        a, b = seeds.values()
        paired.append(
            dict(
                stage=stage,
                png_only=len(a - b),
                jpeg_only=len(b - a),
                both=len(a & b),
                either=len(a | b),
                neither=len(by_seed) - len(a | b),
            )
        )
    export(out / "source_pairs.csv", paired)
    stats = dict(
        runs=n,
        sources=len(by_seed),
        unique_files=len(seen_files),
        unique_rgb=len(seen_rgb),
        shared_with_fixed=0,
        **counts(rows),
        distinct_payloads=len({r["payload"] for r in positives}),
        distinct_typed_ids=len({(r["kind"], r["identifier"]) for r in ok}),
        full_ecc=sum(r["ecc_utilization"] == 1 for r in positives),
        accepted_full_ecc=sum(r["ecc_utilization"] == 1 for r in ok),
        distance_mismatches=sum(
            r["protected_distance"] != r["corrected_bits"] for r in positives
        ),
        accepted_distance_mismatches=sum(
            r["protected_distance"] != r["corrected_bits"] for r in ok
        ),
    )
    (out / "totals.json").write_text(
        json.dumps(stats, indent=2) + "\n", encoding="ascii"
    )
    print(
        f"Verified {n} runs, {len(by_seed)} distinct sources, {len(seen_files)} unique files and {len(seen_rgb)} distinct RGB hashes."
    )
    print(
        f"{len(positives)} Adobe detections and {len(ok)} accepted IDs. No seed, file or pixel overlap with the fixed controls."
    )
    if verify_images:
        print(f"Verified all {len(identities)} separate files on disk.")
    if compare:
        (out / "differences.json").write_text(
            json.dumps(comparisons, indent=2) + "\n", encoding="ascii"
        )
        print(f"Readings differing from reference: {len(comparisons)}.")
        check(not comparisons, "See differences.json")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("runs", type=Path)
    p.add_argument("--out", type=Path, required=True, help="folder for derived data")
    p.add_argument(
        "--verify-images",
        action="store_true",
        help="rehash the generated samples on disk",
    )
    p.add_argument(
        "--compare",
        type=Path,
        help="compare each field with a reference runs directory",
    )
    args = p.parse_args()
    audit(args.runs, args.out, args.verify_images, args.compare)
