"""Audit fresh scans against their first run and the archived experimental baseline."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

STATS = (
    "mean_abs_logit",
    "p10_abs_logit",
    "schema_min_abs_logit",
    "corrected_bits",
    "correction_capacity",
    "ecc_utilization",
)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def lines(path):
    return [json.loads(line) for line in path.read_text(encoding="ascii").splitlines()]


def read_table(path):
    with path.open(encoding="ascii", newline="") as f:
        return list(csv.DictReader(f))


def write_table(path, rows):
    with path.open("w", encoding="ascii", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def check(test, context):
    if not test:
        raise ValueError(context)


def baseline_records(folder):
    packets = {Path(i["file"]).name: i for i in lines(folder / "detections.jsonl")}
    cli = {Path(i["file"]).name: i["output"] for i in lines(folder / "cli.jsonl")}
    files = {
        Path(p).name: h
        for h, p in (
            line.split("  ")
            for line in (folder / "SHA256SUMS.txt")
            .read_text(encoding="ascii")
            .splitlines()
        )
    }
    records = {}
    for r in read_table(folder / "measurements.csv"):
        name = Path(r["sample"]).name
        packet = packets.get(name)
        scheme = r["scheme"] or None
        flag = r["status"] != "not-detected"
        accepted = r["status"] == "compatible"
        check(flag == (packet is not None), name)
        check(accepted == (name in cli), name)
        ident = json.loads(r["identifier_json"]) if accepted else None
        if accepted:
            check(
                ident == cli[name]["identifier"] and r["kind"] == cli[name]["encoding"],
                name,
            )
        row = dict(
            source=int(r["source"]),
            family=r["category"],
            format={"JPEG-75": "JPEG", "PNG": "PNG"}[r["format"]],
            file_sha256=files[name],
            pixel_sha256=r["pixel_sha256"],
            status=r["status"],
            adobe=flag,
            scheme=scheme,
            kind=r["kind"] or None,
            identifier=ident,
        )
        for key in STATS:
            row[key] = float(r[key]) if r[key] else None
        if accepted:
            check(
                cli[name]["status"] == row["status"]
                and cli[name]["scheme"] == scheme
                and cli[name]["stats"] == {key: row[key] for key in STATS},
                name,
            )
        if packet:
            length = {"BCH_SUPER": 40, "BCH_5": 61, "BCH_4": 68, "BCH_3": 75}[scheme]
            row.update(
                raw_bits=packet["raw"],
                payload=packet["reencoded"][:length],
                selector_match=packet["ss_match"],
                reencoded=packet["reencoded"],
                protected_distance=packet["protected_distance"],
            )
            check(
                packet["reported"] == row["corrected_bits"]
                and packet["compatible"] == accepted,
                name,
            )
        check(name not in records, name)
        records[name] = row
    check(
        len(records) == 2048 and set(records) == set(files), "bad reference inventory"
    )
    return records


def escaped(identifier):
    if identifier is None:
        return ""
    return "".join(
        c if " " <= c <= "~" and c != "\\" else f"\\x{ord(c):02X}" for c in identifier
    )


def catalog(r):
    name = r["file"]
    ident = r["identifier"]
    # Keep digit strings and bit fields as text on import. JSONL is the raw record.
    return dict(
        file=name,
        source=r["source"],
        family=r["family"],
        format=r["format"],
        status=r["status"],
        scheme=r["scheme"],
        identifier_escaped=escaped(ident),
        identifier_type=r["kind"],
        identifier_json=json.dumps(ident) if ident is not None else "",
        reason=r["reason"],
        **{k: r[k] for k in STATS},
        version=r["raw_bits"][-4:],
        protected_prefix=r["payload"][:4],
        selector_match=r["selector_match"],
        payload_length=len(r["payload"]),
        payload_bits=r["payload"],
        raw_100_bits=r["raw_bits"],
        reencoded_100_bits=r["reencoded"],
        protected_distance=r["protected_distance"],
    )


def audit(folder, baseline, output, verify_images):
    output.mkdir(parents=True, exist_ok=True)
    reference = baseline_records(baseline)
    checks = read_table(folder / "checks.csv")
    summary = read_table(folder / "summary.csv")
    config = json.loads((folder / "environment.json").read_text())
    check(config["runs"] == len(checks), "not all runs are complete")
    check(len(summary) == 3 * len(checks), "run count differs")
    previous = {}
    diffs = []
    by_run = []
    payloads = []
    all_images = set()
    for n, log in enumerate(checks, 1):
        run = folder / f"run-{n:02d}"
        check(int(log["run"]) == n, "run order")
        check(len(set(log["worker_pids"].split())) == config["workers"], "worker count")
        for item in ("readings", "detections"):
            check(digest(run / f"{item}.jsonl") == log[item + "_sha256"], str(run))
        rows = lines(run / "readings.jsonl")
        positives = [r for r in rows if r["adobe"]]
        check(positives == lines(run / "detections.jsonl"), str(run))
        check(
            len(rows) == len(reference)
            and {r["file"] for r in rows} == reference.keys(),
            "file inventory",
        )
        if verify_images:
            check(
                {p.name for p in (run / "samples").iterdir()} == reference.keys(),
                "unexpected files",
            )
        counts = Counter()
        for r in rows:
            name = r["file"]
            check(
                len(r["raw_bits"]) == 100 and not set(r["raw_bits"]) - set("01"), name
            )
            check((r["status"] == "compatible") == (r["identifier"] is not None), name)
            check((r["status"] == "incompatible") == bool(r["reason"]), name)
            check(
                r["adobe"]
                == (r["payload"] is not None)
                == (r["status"] != "not-detected"),
                name,
            )
            if verify_images:
                path = run / "samples" / name
                check(
                    not path.is_symlink() and digest(path) == r["file_sha256"],
                    str(path),
                )
                identity = (path.stat().st_dev, path.stat().st_ino)
                check(identity not in all_images, "image files share an inode")
                all_images.add(identity)
            if n == 1:
                previous[name] = r
            for target, ref in (
                ("first", previous[name]),
                ("baseline", reference[name]),
            ):
                delta = [k for k in ref if r[k] != ref[k]]
                if delta:
                    diffs.append(dict(run=n, file=name, against=target, fields=delta))
                    counts[target] += 1
                    for k in delta:
                        counts[target + "_" + k] += 1
                    if set(delta).intersection(STATS):
                        counts[target + "_stats"] += 1
                    if set(delta).intersection(
                        ("status", "scheme", "adobe", "kind", "payload", "identifier")
                    ):
                        counts[target + "_decisions"] += 1
            if r["adobe"]:
                check(
                    len(r["reencoded"]) == 100
                    and r["reencoded"].startswith(r["payload"]),
                    name,
                )
                check(
                    r["protected_distance"]
                    == sum(
                        x != y for x, y in zip(r["raw_bits"][:96], r["reencoded"][:96])
                    ),
                    name,
                )
                check(
                    r["ecc_utilization"]
                    == r["corrected_bits"] / r["correction_capacity"],
                    name,
                )
                check(
                    len(r["payload"])
                    == {"BCH_SUPER": 40, "BCH_5": 61, "BCH_4": 68, "BCH_3": 75}[
                        r["scheme"]
                    ],
                    name,
                )
                check(
                    r["selector_match"] == (r["raw_bits"][-2:] == r["payload"][:2]),
                    name,
                )
                payloads.append(dict(run=n, **catalog(r)))
        for fmt in ("PNG", "JPEG", "Total"):
            actual = [r for r in rows if fmt == "Total" or r["format"] == fmt]
            det = [r for r in actual if r["adobe"]]
            acc = [r for r in actual if r["status"] == "compatible"]
            saved = next(
                s for s in summary if int(s["run"]) == n and s["format"] == fmt
            )
            for key, count in dict(
                images=len(actual),
                adobe=len(det),
                accepted=len(acc),
                incompatible=len(det) - len(acc),
                detected_sources=len({r["source"] for r in det}),
                accepted_sources=len({r["source"] for r in acc}),
            ).items():
                check(int(saved[key]) == count, f"{n}/{fmt}/{key}")
            for key, subset in (("adobe_percent", det), ("accepted_percent", acc)):
                check(
                    float(saved[key]) == round(100 * len(subset) / len(actual), 8),
                    f"{n}/{fmt}/{key}",
                )
        by_run.append(
            dict(
                run=n,
                files=len(rows),
                adobe=len(positives),
                accepted=sum(r["status"] == "compatible" for r in rows),
                different_records_vs_first=counts["first"],
                different_logit_vectors_vs_first=counts["first_logits_sha256"],
                different_raw_packets_vs_first=counts["first_raw_bits"],
                different_stats_vs_first=counts["first_stats"],
                different_decisions_vs_first=counts["first_decisions"],
                different_records_vs_baseline=counts["baseline"],
                different_files_vs_baseline=counts["baseline_file_sha256"],
                different_pixels_vs_baseline=counts["baseline_pixel_sha256"],
                different_stats_vs_baseline=counts["baseline_stats"],
                different_decisions_vs_baseline=counts["baseline_decisions"],
            )
        )
    write_table(output / "comparisons.csv", by_run)
    write_table(output / "payloads-by-run.csv", payloads)
    variants = {}
    for record in payloads:
        row = {k: v for k, v in record.items() if k != "run"}
        key = json.dumps(row, sort_keys=True)
        if key not in variants:
            variants[key] = dict(row, run_count=0, runs=[])
        variants[key]["runs"].append(record["run"])
        variants[key]["run_count"] += 1
    for variant in variants.values():
        variant["runs"] = " ".join(map(str, variant["runs"]))
    records = sorted(variants.values(), key=lambda r: r["file"])
    write_table(output / "payloads.csv", records)
    write_table(
        output / "accepted.csv", [r for r in records if r["status"] == "compatible"]
    )
    (output / "differences.json").write_text(
        json.dumps(diffs, indent=2) + "\n", encoding="ascii"
    )
    print(
        f"{len(by_run)} runs, {len(payloads)} detections, {len(variants)} distinct file/payload records"
    )
    print(f"{len(diffs)} record comparisons with differences.")
    if verify_images:
        print(f"{len(all_images)} distinct generated files rehashed on disk.")
    print(
        f"{len(set(r['readings_sha256'] for r in checks))} distinct all-read log hashes."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    parser.add_argument(
        "--baseline",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "baseline",
    )
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--verify-images",
        action="store_true",
        help="rehash every file in the fresh run directories",
    )
    a = parser.parse_args()
    audit(a.runs, a.baseline, a.out, a.verify_images)
