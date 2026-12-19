"""Build the unmarked series tables, accepted ID catalog and offline viewer."""

from __future__ import annotations

import argparse
import csv
import html
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
FORMATS = (
    "png",
    "jpeg-75",
    "jpeg-50",
    "jpeg-30",
    "jpeg-20",
    "jpeg-15",
    "jpeg-10",
    "jpeg-5",
)
SCHEMES = ("BCH_SUPER", "BCH_5", "BCH_4", "BCH_3")
CAPACITY = dict(zip(SCHEMES, (8, 5, 4, 3), strict=True))
TYPES = (
    "ASCII5",
    "ASCII6",
    "ASCII7",
    "UInt36",
    "UInt64",
    "Invalid 57-bit integer",
    "Invalid 71-bit integer",
)
REASONS = (
    "selector mismatch",
    "integer width",
    "ASCII5 terminator",
    "ASCII6 padding",
    "ASCII6 empty",
    "ASCII7 terminator",
    "binary frame",
)
VIEWER = "TrustMarkID-unmarked-jpeg-series.html"
N = 10_240
Row = dict[str, Any]


def check(ok: bool, key: object) -> None:
    if not ok:
        raise ValueError(key)


def read(path: Path) -> list[Row]:
    with path.open(encoding="utf8", newline="") as source:
        return list(csv.DictReader(source))


def write(path: Path, rows: list[Row]) -> None:
    with path.open("x", encoding="utf8", newline="") as dst:
        writer = csv.DictWriter(dst, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def total(rows: list[Row], key: str) -> int:
    return sum(int(r[key]) for r in rows)


def count(rows: list[Row], key: str, value: str) -> int:
    return sum(r[key] == value for r in rows)


def outcomes(rows: list[Row]) -> Row:
    n = len(rows)
    a = count(rows, "decision", "accepted")
    return dict(detected=n, accepted=a, rejected=n - a)


def summarize(fmt: str, rows: list[Row], sources: int) -> Row:
    n = sources * (len(FORMATS) if fmt == "all" else 1)
    return dict(
        format=fmt,
        files=n,
        undetected=n - len(rows),
        **outcomes(rows),
        detected_pct=100 * len(rows) / n,
        accepted_pct=100 * count(rows, "decision", "accepted") / n,
        full_capacity=sum(
            r["corrected_bits"] == r["correction_capacity"] for r in rows
        ),
        noncanonical=total(rows, "noncanonical"),
        selector_mismatch=total(rows, "selector_mismatch"),
        both=total(rows, "both"),
        differs_from_00ss=total(rows, "differs_from_00ss"),
        accepted_noncanonical=sum(
            int(r["noncanonical"]) for r in rows if r["decision"] == "accepted"
        ),
        accepted_matches_00ss=sum(
            r["decision"] == "accepted" and r["differs_from_00ss"] == "0" for r in rows
        ),
    )


def flags(fmt: str, status: str, rows: list[Row]) -> Row:
    hi, lo, both, union = (
        total(rows, k)
        for k in ("noncanonical", "selector_mismatch", "both", "differs_from_00ss")
    )
    check(hi + lo - both == union and (not lo or status != "accepted"), (fmt, status))
    return dict(
        format=fmt,
        decision=status,
        files=len(rows),
        noncanonical=hi,
        selector_mismatch=lo,
        high_only=hi - both,
        selector_only=lo - both,
        both=both,
        differs_from_00ss=union,
        matches_00ss=len(rows) - union,
        selector_one_bit=count(rows, "selector_difference_bits", "1"),
        selector_two_bits=count(rows, "selector_difference_bits", "2"),
        **{
            f"distance_{i}_from_00ss": count(rows, "version_difference_bits", str(i))
            for i in range(5)
        },
    )


def codewords(fmt: str, status: str, rows: list[Row]) -> Row:
    n = len(rows)
    used = total(rows, "corrected_bits")
    cap = total(rows, "correction_capacity")
    d = total(rows, "reencoding_distance")
    pd = total(rows, "payload_differences")
    ec = total(rows, "ecc_differences")
    check(d == pd + ec, (fmt, status))
    return dict(
        format=fmt,
        decision=status,
        files=n,
        capacity_bits=cap,
        corrected_bits=used,
        full_capacity=sum(
            r["corrected_bits"] == r["correction_capacity"] for r in rows
        ),
        mean_utilization_pct=100 * sum(float(r["ecc_utilization"]) for r in rows) / n
        if n
        else "",
        distance_bits=d,
        mean_distance=d / n if n else "",
        payload_differences=pd,
        ecc_differences=ec,
        payload_only=sum(
            r["ecc_differences"] == "0" and r["payload_differences"] != "0"
            for r in rows
        ),
        ecc_only=sum(
            r["ecc_differences"] != "0" and r["payload_differences"] == "0"
            for r in rows
        ),
        both_regions=sum(
            r["ecc_differences"] != "0" and r["payload_differences"] != "0"
            for r in rows
        ),
        distance_ne_reported=sum(
            r["reencoding_distance"] != r["corrected_bits"] for r in rows
        ),
        distance_over_capacity=sum(
            int(r["reencoding_distance"]) > int(r["correction_capacity"]) for r in rows
        ),
    )


def details(fmt: str, rows: list[Row]) -> list[Row]:
    groups: dict[tuple[str, int, int], list[Row]] = defaultdict(list)
    for r in rows:
        groups[
            r["scheme"], int(r["corrected_bits"]), int(r["reencoding_distance"])
        ].append(r)
    result = []
    for scheme, used, d in sorted(
        groups, key=lambda t: (SCHEMES.index(t[0]), t[1], t[2])
    ):
        pool = groups[scheme, used, d]
        result.append(
            dict(
                format=fmt,
                scheme=scheme,
                corrected_bits=used,
                capacity=CAPACITY[scheme],
                utilization_pct=100 * used / CAPACITY[scheme],
                reencoding_distance=d,
                **outcomes(pool),
                payload_differences=total(pool, "payload_differences"),
                ecc_differences=total(pool, "ecc_differences"),
            )
        )
    return result


def source_check(rows: list[Row], sources: list[Row]) -> list[Row]:
    index = {(r["seed"], r["format"]): r["decision"] for r in rows}
    check(len(index) == len(rows), "duplicate detections")
    for r in sources:
        for fmt in FORMATS:
            check(index.get((r["seed"], fmt), "not-detected") == r[fmt], r)
        check(sum(r[fmt] != "not-detected" for fmt in FORMATS) == int(r["detected"]), r)
        check(sum(r[fmt] == "accepted" for fmt in FORMATS) == int(r["accepted"]), r)
    check(total(sources, "detected") == len(rows), "sources")
    return [
        dict(
            number_of_formats=n,
            detected_sources=count(sources, "detected", str(n)),
            accepted_sources=count(sources, "accepted", str(n)),
        )
        for n in range(len(FORMATS) + 1)
    ]


def paired(rows: list[Row]) -> list[Row]:
    """Count shared sources and matching accepted IDs for each encoding pair."""
    groups = {
        fmt: {r["seed"]: r for r in rows if r["format"] == fmt} for fmt in FORMATS
    }
    pairs = []
    for i, first in enumerate(FORMATS):
        left = groups[first]
        for second in FORMATS[i + 1 :]:
            right = groups[second]
            common = left.keys() & right.keys()
            accepted = [
                seed
                for seed in common
                if left[seed]["decision"] == right[seed]["decision"] == "accepted"
            ]
            same = sum(
                all(
                    left[s][k] == right[s][k]
                    for k in ("matched_type", "identifier_json")
                )
                for s in accepted
            )
            pairs.append(
                dict(
                    first=first,
                    second=second,
                    both_detected=len(common),
                    both_accepted=len(accepted),
                    same_type_and_id=same,
                    different_type_or_id=len(accepted) - same,
                )
            )
    return pairs


def quote(s: str) -> str:
    text = html.escape(s, quote=False)
    for c in "\\|`*_[]":
        text = text.replace(c, f"&#{ord(c)};")
    return f"<code>{text}</code>"


def accepted(rows: list[Row]) -> str:
    out = [
        "# IDs accepted on unmarked files",
        "",
        "[Report](README.md) \u00b7 [Every detection](evidence/detections.csv) \u00b7 [Accepted CSV](evidence/accepted.csv) \u00b7 [Offline viewer](TrustMarkID-unmarked-jpeg-series.html)",
        "",
        "Each row is a false positive. A seed identifies the same source across all eight encodings. Strings use JSON escapes to preserve spaces and control characters. The four version bits are the raw Adobe field. The protected prefix contains the recovered scheme selector and type tag. The distance counts differences across the 96 protected positions only.",
        "",
    ]
    for fmt in FORMATS:
        group = [r for r in rows if r["format"] == fmt]
        out.extend(["## " + fmt.upper().replace("-", " "), ""])
        if not group:
            out.extend(["No accepted IDs.", ""])
            continue
        out.extend(
            [
                "| Seed | Family | Scheme | Version | Prefix | Type | ID | Corrections | Distance | Payload + ECC differences |",
                "| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |",
            ]
        )
        for r in group:
            out.append(
                "| "
                + " | ".join(
                    [
                        r["seed"],
                        r["family"],
                        r["scheme"],
                        quote(r["version_bits"]),
                        quote(r["payload_bits"][:4]),
                        r["matched_type"],
                        quote(r["identifier_json"]),
                        r["corrected_bits"] + "/" + r["correction_capacity"],
                        r["reencoding_distance"],
                        r["payload_differences"] + " + " + r["ecc_differences"],
                    ]
                )
                + " |"
            )
        out.append("")
    return "\n".join(out)


def viewer(output: Path, rows: list[Row], n: int) -> None:
    page = (HERE / VIEWER).read_text(encoding="utf8")
    marker = '<script type="application/json" id="evidence">'
    head, rest = page.split(marker)
    _, tail = rest.split("</script>", 1)
    # Only embed fields the offline viewer needs. Binary strings keep leading zeros.
    fields = "seed format family decision reason version_bits scheme protected_ss type_bits candidate_type identifier_json corrected_bits correction_capacity reencoding_distance payload_differences ecc_differences positions_0_based observed_96 reencoded_96 detail".split()
    data = dict(
        sources=n,
        formats=FORMATS,
        fields=fields,
        rows=[[r[k] for k in fields] for r in rows],
    )
    encoded = (
        json.dumps(data, separators=(",", ":"))
        .replace("<", r"\u003c")
        .replace(">", r"\u003e")
        .replace("&", r"\u0026")
    )
    (output / VIEWER).write_text(
        head + marker + encoded + "</script>" + tail, encoding="utf8", newline="\n"
    )


def build(rows: list[Row], sources: list[Row], output: Path) -> None:
    for r in rows:
        check(
            r["candidate_type"] in TYPES and r["decision"] in {"accepted", "rejected"},
            r["seed"],
        )
        check(
            (r["reason"] in REASONS)
            if r["decision"] == "rejected"
            else (not r["reason"] and r["candidate_type"] == r["matched_type"]),
            r["seed"],
        )
        check(int(r["correction_capacity"]) == CAPACITY[r["scheme"]], r["seed"])
    output.mkdir()
    results = output / "evidence"
    results.mkdir()
    write(results / "source_counts.csv", source_check(rows, sources))
    write(results / "pairs.csv", paired(rows))
    valid = [r for r in rows if r["decision"] == "accepted"]
    write(results / "accepted.csv", valid)
    (output / "accepted.md").write_text(accepted(valid), encoding="utf8", newline="\n")
    quality = []
    reasons = []
    types = []
    tags = []
    versions = []
    version_flags = []
    distances = []
    corrections = []
    for fmt in (*FORMATS, "all"):
        pool = rows if fmt == "all" else [r for r in rows if r["format"] == fmt]
        quality.append(summarize(fmt, pool, len(sources)))
        for reason in REASONS:
            why = [r for r in pool if r["reason"] == reason]
            reasons.append(
                dict(
                    format=fmt,
                    reason=reason,
                    files=len(why),
                    **{k: count(why, "candidate_type", k) for k in TYPES},
                )
            )
        for k in TYPES:
            group = [r for r in pool if r["candidate_type"] == k]
            types.append(
                dict(
                    format=fmt,
                    candidate_type=k,
                    **outcomes(group),
                    selector_conflicts=total(group, "selector_mismatch"),
                )
            )
        for i in range(4):
            tt = f"{i:02b}"
            tags.append(
                dict(
                    format=fmt,
                    tt=tt,
                    **outcomes([r for r in pool if r["type_bits"] == tt]),
                )
            )
        for v in range(16):
            version = f"{v:04b}"
            group = [r for r in pool if r["version_bits"] == version]
            versions.append(
                dict(
                    format=fmt,
                    version=version,
                    canonical=int(v < 4),
                    scheme=SCHEMES[v % 4],
                    **outcomes(group),
                    selector_mismatch=total(group, "selector_mismatch"),
                    **{
                        f"ss_{i:02b}": count(group, "protected_ss", f"{i:02b}")
                        for i in range(4)
                    },
                )
            )
        corrections.extend(details(fmt, pool))
        for status in ("detected", "accepted", "rejected"):
            section = (
                pool
                if status == "detected"
                else [r for r in pool if r["decision"] == status]
            )
            version_flags.append(flags(fmt, status, section))
            distances.append(codewords(fmt, status, section))
    for name, table in (
        ("quality", quality),
        ("reasons", reasons),
        ("types", types),
        ("tags", tags),
        ("versions", versions),
        ("version_checks", version_flags),
        ("ecc", corrections),
        ("distances", distances),
    ):
        write(results / f"{name}.csv", table)
    viewer(output, rows, len(sources))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "audit", type=Path, help="directory with detections.csv and sources.csv"
    )
    parser.add_argument("output", type=Path, help="new directory")
    args = parser.parse_args()
    rows = read(args.audit / "detections.csv")
    sources = read(args.audit / "sources.csv")
    check(
        len(sources) == N and len({r["seed"] for r in sources}) == N,
        "expected one set of 10240 sources",
    )
    build(rows, sources, args.output)


if __name__ == "__main__":
    main()
