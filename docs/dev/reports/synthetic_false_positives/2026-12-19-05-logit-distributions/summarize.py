"""Join model scores to the corrected audit and evaluate the three cutoffs."""

import argparse
import csv
import hashlib
import json
import math
import statistics as stats
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

Record = dict[str, Any]

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent / "2026-12-19-02-independent-seeds" / "runs"
AUDIT = HERE.parent / "2026-12-19-04-detection-audit" / "evidence"
LIMITS = {"mean_abs_logit": 0.5, "p10_abs_logit": 0.05, "schema_min_abs_logit": 0.5}
FORMATS = ["PNG", "JPEG-75", "JPEG-50", "JPEG-30", "JPEG-20", "JPEG-10", "JPEG-5"]
PAGE = "TrustMarkID-logit-distributions.html"


def read(path: Path) -> list[Record]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path: Path, rows: list[Record]) -> None:
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def require(condition: bool, message: object) -> None:
    if not condition:
        raise ValueError(message)


def audit_scores() -> tuple[list[Record], set[str]]:
    for path, expected in (
        (
            RUNS / "checks.csv",
            "2d5fc71437c2f87019d68743af74ff7fd64e76d48560a3a1699b3c30f97ed6a8",
        ),
        (
            AUDIT / "detections.csv",
            "4e180dbded0b89067721424a7a094a5d573515ef3ff629d0a6765b17d2719455",
        ),
    ):
        require(hashlib.sha256(path.read_bytes()).hexdigest() == expected, path)
    columns = "run seed file format family scheme decision matched_type".split()
    audit = read(AUDIT / "detections.csv")
    wanted = {(r["run"], r["file"]): r for r in audit}
    require(len(wanted) == len(audit) == 428, "incomplete or duplicate audit rows")
    scores: dict[tuple[str, str], Record] = {}
    seen = set()
    seeds = set()
    for run in read(RUNS / "checks.csv"):
        path = RUNS / f"run-{int(run['run']):02d}" / "readings.jsonl"
        data = path.read_bytes()
        require(hashlib.sha256(data).hexdigest() == run["readings_sha256"], path)
        for line in data.splitlines():
            sample = json.loads(line)
            key = str(sample["run"]), sample["file"]
            require(key not in seen and key[0] == run["run"], key)
            seen.add(key)
            seeds.add(str(sample["seed"]))
            if key not in wanted:
                continue
            row = wanted[key]
            for field in ("seed", "family", "format"):
                require(str(sample[field]) == row[field], (key, field))
            require(sample["raw_bits"] == row["observed_96"] + row["version_bits"], key)
            # Only the scores come from the inference logs. Use the audit decisions.
            scores[key] = {k: row[k] for k in columns} | {k: sample[k] for k in LIMITS}
    require(len(seen) == 20480 and len(seeds) == 10240, "incorrect audit population")
    require(wanted.keys() == scores.keys(), "missing model outputs")
    rows = [scores[key] for key in wanted]
    require(len({r["seed"] for r in rows}) == 422, "incorrect detected source count")
    require(sum(r["decision"] == "accepted" for r in rows) == 31, "incorrect ID count")
    return rows, seeds


def check_controls(rows: list[Record], audit_seeds: set[str]) -> None:
    sources: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        k = row["seed"]
        require(k not in audit_seeds, "control overlaps the original experiment")
        sources[k].append(row["format"])
        marked = bool(row["expected_scheme"])
        require(marked == (23_010_000 <= int(k) < 23_010_256), k)
        require(marked == bool(row["expected_id"]) == bool(row["expected_kind"]), k)
        status = row["status"]
        accepted = status in {"correct", "wrong-id", "false-id"}
        require(accepted == bool(row["observed_id_json"]), k)
        if accepted:
            same = all(
                row["expected_" + f] == row["observed_" + f] for f in ("kind", "scheme")
            )
            same &= row["expected_id"] == json.loads(row["observed_id_json"])
            expected = "correct" if same else ("wrong-id" if marked else "false-id")
            require(status == expected, k)
        else:
            require(status in {"not-detected", "incompatible"}, k)
        if status != "not-detected":
            require(
                int(row["corrected_bits"])
                == int(row["reencoding_distance"])
                <= int(row["correction_capacity"]),
                k,
            )
    require(len(rows) == 3840 and len(sources) == 1280, "incorrect control population")
    for i in range(256):
        require(sources[str(23010000 + i)] == FORMATS, i)
    for i in range(1024):
        require(sources[str(23020000 + i)] == FORMATS[:2], i)
    blocks = Counter(
        (r["family"], r["expected_scheme"])
        for r in rows
        if r["expected_id"] and r["format"] == "PNG"
    )
    require(len(blocks) == 16 and set(blocks.values()) == {16}, "unbalanced controls")


def distribution(group: str, metric: str, values: list[float]) -> Record:
    percentiles = (
        stats.quantiles(values, n=100, method="inclusive")
        if len(values) > 1
        else values * 99
    )
    return {
        "group": group,
        "metric": metric,
        "files": len(values),
        "mean": stats.fmean(values),
        "sample_sd": stats.stdev(values) if len(values) > 1 else "",
        "min": min(values),
        **{f"p{p}": percentiles[p - 1] for p in (5, 10, 25, 50, 75, 90, 95, 99)},
        "max": max(values),
    }


def summarize(rows: list[Record], controls: list[Record], output: Path) -> None:
    groups = {
        "audit_detected": rows,
        "audit_accepted": [r for r in rows if r["decision"] == "accepted"],
        "fresh_detected": [
            r
            for r in controls
            if not r["expected_id"] and r["status"] != "not-detected"
        ],
        "fresh_accepted": [r for r in controls if r["status"] == "false-id"],
        "marked_correct": [r for r in controls if r["status"] == "correct"],
        "marked_wrong": [r for r in controls if r["status"] == "wrong-id"],
    }
    for fmt in FORMATS:
        groups["correct_" + fmt] = [
            r for r in groups["marked_correct"] if r["format"] == fmt
        ]
    distributions = []
    passes = []
    data = {}
    for group, pool in groups.items():
        data[group] = [[float(r[f]) for f in LIMITS] for r in pool]
        for metric, threshold in LIMITS.items():
            values = [float(r[metric]) for r in pool]
            require(all(math.isfinite(v) and v >= 0 for v in values), metric)
            if values:
                distributions.append(distribution(group, metric, values))
            kept = sum(v >= threshold for v in values)
            passes.append(
                dict(
                    group=group,
                    metric=metric,
                    minimum=threshold,
                    files=len(values),
                    kept=kept,
                    dropped=len(values) - kept,
                )
            )
    write(output / "scores.csv", rows)
    write(output / "distributions.csv", distributions)
    write(output / "cutoffs.csv", passes)
    # Update just the data block in the offline viewer. Only numeric scores are embedded.
    page = (HERE / PAGE).read_text(encoding="utf-8")
    start = '<script type="application/json" id="scores">'
    before, block = page.split(start)
    _, after = block.split("</script>", 1)
    chart = {k: v for k, v in data.items() if not k.startswith("correct_")}
    encoded = json.dumps(chart, allow_nan=False, separators=(",", ":"))
    (output / PAGE).write_text(
        before + start + encoded + "</script>" + after, encoding="utf-8", newline="\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("controls", type=Path)
    parser.add_argument("output", type=Path, help="a new directory")
    args = parser.parse_args()
    rows, seeds = audit_scores()
    controls = read(args.controls)
    check_controls(controls, seeds)
    args.output.mkdir()
    summarize(rows, controls, args.output)


if __name__ == "__main__":
    main()
