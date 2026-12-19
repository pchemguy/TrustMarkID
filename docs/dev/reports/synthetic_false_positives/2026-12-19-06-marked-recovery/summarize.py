"""Rebuild the marked recovery tables and case catalog without a model installation."""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
FORMATS = ("PNG", "JPEG-75", "JPEG-50", "JPEG-30", "JPEG-20", "JPEG-10", "JPEG-5")
SCHEMES = ("BCH_SUPER", "BCH_5", "BCH_4", "BCH_3")
LIMITS = dict(zip(SCHEMES, (8, 5, 4, 3), strict=True))
METRICS = ("mean_abs_logit", "p10_abs_logit", "schema_min_abs_logit")
# Minimum mean, 10th percentile and selector magnitude. Zero leaves a score unrestricted.
RULES = {
    "unfiltered": (0, 0, 0),
    "mean_0.5": (0.5, 0, 0),
    "p10_0.05": (0, 0.05, 0),
    "schema_0.5": (0, 0, 0.5),
    "all_three": (0.5, 0.05, 0.5),
    "p10_0.5": (0, 0.5, 0),
    "mean_0.5_and_p10_0.5": (0.5, 0.5, 0),
    "mean_1": (1, 0, 0),
    "mean_2": (2, 0, 0),
    "mean_3": (3, 0, 0),
    "mean_5.25": (5.25, 0, 0),
    "p10_0.9": (0, 0.9, 0),
    "p10_1": (0, 1, 0),
}
Row = dict[str, Any]


def require(condition: bool, where: object) -> None:
    if not condition:
        raise ValueError(where)


def load(runs: Path, checks: Path, count: int = 10) -> list[Row]:
    records: list[Row] = []
    hashes = set()
    identifiers = set()
    png: dict[str, str] = {}
    for run in range(1, count + 1):
        folder = f"run-{run:02}"
        check = json.loads((checks / f"{folder}.json").read_bytes())
        require(check["run"] == run and check["packets"] == 7168, folder)
        wrong = {(str(r["seed"]), r["format"]): r for r in check["wrong"]}
        require(len(wrong) == check["cli_checks"] == len(check["wrong"]), folder)
        for mode, scheme in enumerate(SCHEMES):
            path = runs / folder / f"{scheme}.csv"
            require(
                hashlib.sha256(path.read_bytes()).hexdigest()
                == check["sha256"][path.name],
                path,
            )
            with path.open(encoding="ascii", newline="") as stream:
                batch: list[Row] = list(csv.DictReader(stream))
            require(len(batch) == 1792, path)
            for i, r in enumerate(batch):
                source, j = divmod(i, 7)
                seed = r["seed"]
                key = (seed, r["format"])
                require(
                    int(seed) == 24_000_000 + 10_000 * run + 256 * mode + source, key
                )
                require(
                    r["expected_scheme"] == scheme and r["format"] == FORMATS[j], key
                )
                if not j:
                    require(
                        r["expected_id"] not in identifiers and seed not in png, key
                    )
                    identifiers.add(r["expected_id"])
                    png[seed] = r["status"]
                r["run"] = run
                r["png_status"] = png[seed]
                require(r["file_sha256"] not in hashes, key)
                hashes.add(r["file_sha256"])
                for metric in METRICS:
                    r[metric] = float(r[metric])
                    require(math.isfinite(r[metric]) and r[metric] >= 0, key)
                if r["status"] in ("correct", "wrong-id"):
                    same = (
                        r["expected_id"] == json.loads(r["observed_id_json"])
                        and r["observed_kind"] == r["expected_kind"]
                        and r["observed_scheme"] == scheme
                    )
                    require(same == (r["status"] == "correct"), key)
                    require(
                        LIMITS[r["observed_scheme"]] == int(r["correction_capacity"]),
                        key,
                    )
                    if not same:
                        item = wrong.pop(key)
                        r["errors_96"] = item["errors_96"]
                        r["selector_bit_errors"] = item["errors_ss"]
                        r["embedded_capacity"] = LIMITS[scheme]
                        if r["observed_scheme"] != scheme:
                            r["change"] = "scheme"
                        elif r["observed_kind"] != r["expected_kind"]:
                            r["change"] = "type"
                        else:
                            r["change"] = "value"
                        require(
                            (r["selector_bit_errors"] > 0) == (r["change"] == "scheme"),
                            key,
                        )
                else:
                    require(r["status"] in ("incompatible", "not-detected"), key)
                records.append(r)
        require(not wrong, folder)
    require(len(png) == len(identifiers) == 1024 * count, "source totals")
    return records


def scopes(rows: list[Row]) -> dict[str, list[Row]]:
    jpeg = [r for r in rows if r["format"] != "PNG"]
    pools = {
        "all": rows,
        "verified_png_jpegs": [r for r in jpeg if r["png_status"] == "correct"],
        "other_jpegs": [r for r in jpeg if r["png_status"] != "correct"],
    }
    for fmt in FORMATS[1:]:
        pools["verified_" + fmt] = [
            r for r in pools["verified_png_jpegs"] if r["format"] == fmt
        ]
    for field in ("run", "format", "expected_scheme", "expected_kind", "family"):
        for value in dict.fromkeys(r[field] for r in rows):
            key = f"run-{value:02}" if field == "run" else str(value)
            pools[key] = [r for r in rows if r[field] == value]
    return pools


def outcomes(group: str, rows: list[Row]) -> Row:
    c = Counter(r["status"] for r in rows)
    w = [r for r in rows if r["status"] == "wrong-id"]
    change = Counter(r["change"] for r in w)
    return dict(
        group=group,
        sources=len({r["seed"] for r in rows}),
        files=len(rows),
        not_detected=c["not-detected"],
        incompatible=c["incompatible"],
        accepted=c["correct"] + len(w),
        correct=c["correct"],
        wrong=len(w),
        wrong_sources=len({r["seed"] for r in w}),
        different_scheme=change["scheme"],
        same_scheme_different_type=change["type"],
        same_scheme_and_type=change["value"],
        correct_full_capacity=sum(
            r["status"] == "correct" and r["corrected_bits"] == r["correction_capacity"]
            for r in rows
        ),
        wrong_full_capacity=sum(
            r["corrected_bits"] == r["correction_capacity"] for r in w
        ),
    )


def rate(n: int, d: int) -> str:
    return f"{100 * n / d:.6f}" if d else ""


def passes(row: Row, rule: str) -> bool:
    a, b, c = RULES[rule]
    return bool(row[METRICS[0]] >= a and row[METRICS[1]] >= b and row[METRICS[2]] >= c)


def evaluate(group: str, rows: list[Row]) -> list[Row]:
    bad = [r for r in rows if r["status"] == "wrong-id"]
    good = [r for r in rows if r["status"] == "correct"]
    output = []
    for rule, (a, b, c) in RULES.items():
        kept = [r for r in bad if passes(r, rule)]
        lost = [r for r in good if not passes(r, rule)]
        n = len(good) - len(lost)
        output.append(
            dict(
                group=group,
                rule=rule,
                min_mean=a,
                min_p10=b,
                min_schema=c,
                wrong=len(bad),
                wrong_removed=len(bad) - len(kept),
                wrong_removed_pct=rate(len(bad) - len(kept), len(bad)),
                wrong_kept=len(kept),
                wrong_sources_kept=len({r["seed"] for r in kept}),
                correct=len(good),
                correct_lost=len(lost),
                correct_lost_pct=rate(len(lost), len(good)),
                correct_kept=n,
                retained_total=n + len(kept),
                wrong_pct_of_retained=rate(len(kept), n + len(kept)),
                changed_scheme_kept=sum(r["change"] == "scheme" for r in kept),
                changed_type_only_kept=sum(r["change"] == "type" for r in kept),
                same_scheme_type_kept=sum(r["change"] == "value" for r in kept),
            )
        )
    return output


def distribution(group: str, status: str, rows: list[Row], metric: str) -> Row:
    values = [r[metric] for r in rows]
    p = (
        statistics.quantiles(values, n=100, method="inclusive")
        if len(values) > 1
        else values * 99
    )
    return dict(
        group=group,
        status=status,
        metric=metric,
        files=len(values),
        mean=statistics.fmean(values),
        min=min(values),
        p05=p[4],
        p25=p[24],
        median=p[49],
        p75=p[74],
        p95=p[94],
        max=max(values),
    )


def write(file: Path, rows: list[Row]) -> None:
    with file.open("x", encoding="utf-8", newline="") as dst:
        writer = csv.DictWriter(dst, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def overlap(group: str, rows: list[Row], metric: str) -> Row:
    """Observed limits for a rule keeping scores at or above a minimum."""
    correct = [r[metric] for r in rows if r["status"] == "correct"]
    wrong = [r[metric] for r in rows if r["status"] == "wrong-id"]
    first_correct = min(correct)
    last_wrong = max(wrong)
    lost = sum(v <= last_wrong for v in correct)
    caught = sum(v < first_correct for v in wrong)
    return dict(
        group=group,
        metric=metric,
        wrong=len(wrong),
        correct=len(correct),
        min_correct=first_correct,
        max_wrong=last_wrong,
        max_wrong_removed_without_correct_loss=caught,
        min_correct_lost_to_remove_all_wrong=lost,
        min_correct_lost_pct=rate(lost, len(correct)),
    )


def export_case(r: Row) -> Row:
    fields = (
        "run",
        "seed",
        "family",
        "format",
        "png_status",
        "expected_scheme",
        "expected_kind",
        "expected_id",
        "observed_scheme",
        "observed_kind",
        "observed_id_json",
        "change",
        "errors_96",
        "embedded_capacity",
        "selector_bit_errors",
        "corrected_bits",
        "correction_capacity",
        "reencoding_distance",
        *METRICS,
    )
    return {k: r[k] for k in fields} | {
        rule: int(passes(r, rule)) for rule in RULES if rule != "unfiltered"
    }


def quote(s: str) -> str:
    # Keep control characters escaped and protect Markdown table delimiters.
    text = html.escape(s, quote=False)
    for c in "\\|`*_[]":
        text = text.replace(c, f"&#{ord(c)};")
    return f"<code>{text}</code>"


def catalog(wrong: list[Row]) -> str:
    lines = [
        "# Incorrect IDs accepted by TrustMarkID",
        "",
        "[Report](README.md) · [Full case data and cutoff decisions](evidence/wrong.csv) · [Interactive comparison](TrustMarkID-marked-recovery.html)",
        "",
        "Each row represents one accepted file whose recovered ID differs from the embedded ID. A seed identifies the source across formats. The PNG column gives the outcome for the original marked PNG. Recovered IDs use JSON escaping so spaces and control characters remain visible.",
        "",
        "The three scores are the mean absolute logit, 10th percentile of absolute logits and minimum absolute logit of the two scheme bits. Errors compare the 96 protected bits with the original codeword. Distance compares the same bits with the recovered codeword. Each denominator is the capacity of the corresponding scheme. Use the CSV for unrounded scores and every cutoff decision.",
        "",
    ]
    for run in sorted({r["run"] for r in wrong}):
        rows = [r for r in wrong if r["run"] == run]
        lines.extend(
            [
                f"## Run {run:02}",
                "",
                f"[All files](runs/run-{run:02}/) · {len(rows)} incorrect reads on {len({r['seed'] for r in rows})} sources.",
                "",
                "| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |",
                "| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |",
            ]
        )
        for r in rows:
            lines.append(
                "| "
                + " | ".join(
                    [
                        r["seed"],
                        r["format"],
                        r["png_status"],
                        r["expected_scheme"] + " " + r["expected_kind"],
                        quote(r["expected_id"]),
                        r["observed_scheme"] + " " + r["observed_kind"],
                        quote(r["observed_id_json"]),
                        f"{r['errors_96']}/{r['embedded_capacity']}",
                        f"{r['reencoding_distance']}/{r['correction_capacity']}",
                        *[f"{r[k]:.6f}" for k in METRICS],
                    ]
                )
                + " |"
            )
        lines.append("")
    return "\n".join(lines)


def viewer(output: Path, counts: list[Row], tests: list[Row], cases: list[Row]) -> None:
    name = "TrustMarkID-marked-recovery.html"
    marker = '<script type="application/json" id="evidence">'
    head, block = (ROOT / name).read_text(encoding="utf8").split(marker)
    _, tail = block.split("</script>", 1)

    def compact(rows: list[Row]) -> list[list[Any]]:
        return [list(rows[0])] + [list(r.values()) for r in rows]

    data = json.dumps(
        dict(counts=compact(counts), tests=compact(tests), cases=compact(cases)),
        separators=(",", ":"),
        allow_nan=False,
    )
    data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    (output / name).write_text(
        head + marker + data + "</script>" + tail, encoding="utf8", newline="\n"
    )


def analyze(rows: list[Row], output: Path) -> None:
    output.mkdir()
    dest = output / "evidence"
    dest.mkdir()
    groups = scopes(rows)
    counts = [outcomes(k, v) for k, v in groups.items()]
    tests = [result for k, v in groups.items() for result in evaluate(k, v)]
    write(dest / "outcomes.csv", counts)
    write(dest / "cutoffs.csv", tests)
    write(
        dest / "overlap.csv",
        [
            overlap(k, groups[k], m)
            for k in ("all", "verified_png_jpegs")
            for m in METRICS
        ],
    )
    write(
        dest / "distributions.csv",
        [
            distribution(k, status, pool, m)
            for k, v in groups.items()
            for status in ("correct", "wrong-id")
            if (pool := [r for r in v if r["status"] == status])
            for m in METRICS
        ],
    )
    wrong = [r for r in rows if r["status"] == "wrong-id"]
    cases = [export_case(r) for r in wrong]
    write(dest / "wrong.csv", cases)
    viewer(output, counts, tests, cases)
    (output / "cases.md").write_text(catalog(wrong), encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    parser.add_argument("checks", type=Path)
    parser.add_argument("output", type=Path, help="a new directory")
    args = parser.parse_args()
    analyze(load(args.runs, args.checks), args.output)


if __name__ == "__main__":
    main()
