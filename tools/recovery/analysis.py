"""Summarize audited recovery blocks without importing Adobe or PyTorch."""

from __future__ import annotations

import argparse
import csv
import html
import json
import math
from collections import Counter, defaultdict
from collections.abc import Iterable, Iterator
from pathlib import Path
from typing import Any

import design as d

POLICIES = ("none", "upper", "full", "either")
LABELS = (
    "Current validation",
    "Reject upper bits != 00",
    "Reject exhausted ECC",
    "Reject either condition",
)
STATES = ("not-detected", "incompatible", "correct", "wrong-id")
ACCEPTED = STATES[2:]
GROUPS = ("all", *d.FORMATS)
Counts = Counter[str]
Record = dict[str, Any]


def rejections(r: d.Row) -> list[str]:
    failed = []
    if r["upper_bits"] != "00":
        failed.append("upper")
    if r["corrected_bits"] == r["correction_capacity"]:
        failed.append("full")
    if failed:
        failed.append("either")
    return failed


def rate(n: int, m: int) -> str:
    if m and 0 < n / m < 0.001:
        return f"{n / m:.4%}"
    return f"{n / m:.2%}" if m else "-"


def code(s: str) -> str:
    text = html.escape(s, quote=False)
    for ch in "\\|" + chr(96) + "*_[]$":
        text = text.replace(ch, f"&#{ord(ch)};")
    return f"<code>{text}</code>"


def name(fmt: str) -> str:
    return "All files" if fmt == "all" else fmt.upper().replace("-", " ")


def table(head: str, rows: Iterable[Iterable[object]], left: int = 1) -> str:
    labels = head.split("|")

    def render(values: Iterable[object]) -> str:
        cells = [str(v) for v in values]
        d.check(len(cells) == len(labels), head)
        return "| " + " | ".join(cells) + " |"

    return "\n".join(
        [
            render(labels),
            render(["---" if i < left else "---:" for i in range(len(labels))]),
            *(render(r) for r in rows),
        ]
    )


def write(
    path: Path, rows: Iterable[Record], keys: Iterable[str] | None = None
) -> None:
    data = list(rows)
    fields = list(keys) if keys is not None else list(data[0])
    out = io_csv(fields, data)
    d.atomic(path, out)


def io_csv(fields: list[str], rows: list[Record]) -> bytes:
    import io

    with io.StringIO(newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        return stream.getvalue().encode("utf8")


def cell_rows(folder: Path, kind: str, scheme: str) -> Iterator[d.Row]:
    """Require complete manifests, block digests and ordered identities."""
    env = (folder / "environment.json").read_bytes()
    meta = json.loads(env)
    d.check(
        (meta["kind"], meta["scheme"]) == (kind, scheme)
        and meta["controls"] == d.CONTROL_SHA
        and meta["adobe"]["commit_id"] == d.PIN
        and meta["adobe"] == json.loads((folder / "trustmark.json").read_bytes())
        and meta["model"] == "P"
        and meta["binary"]
        and meta["ecc"]
        and meta["strength"] == 1.5,
        folder,
    )
    expected = {"environment.json", "trustmark.json"}
    for i, items in d.groups(kind, scheme):
        block, marker = d.files(folder, i)
        expected.update((block.name, marker.name))
        d.check(d.committed(block, marker, d.sha(env), len(items) * 8), marker)
        outcomes: Counts = Counter()
        for row in d.read_block(block, items):
            outcomes[row["status"]] += 1
            yield row
        note = json.loads(marker.read_bytes())
        d.check(
            note["outcomes"] == outcomes
            and note["wrong_reproduced"] == outcomes["wrong-id"],
            marker,
        )
    d.check(
        {f.name for f in folder.iterdir() if not f.name.startswith(".partial-")}
        == expected,
        folder,
    )


def validate(r: d.Row) -> None:
    key = (r["seed"], r["format"])
    state = r["status"]
    raw, original = r["raw_bits"], r["expected_100"]
    sch = r["expected_scheme"]
    d.check(
        state in STATES
        and len(raw) == len(original) == 100
        and set(raw + original) <= {"0", "1"},
        key,
    )
    d.check(
        int(original[96:], 2) == d.SCHEMES.index(sch) and original[:2] == original[-2:],
        key,
    )
    d.check(
        raw[96:98] == r["upper_bits"]
        and (int(raw[-2:], 2) ^ int(original[-2:], 2)).bit_count()
        == int(r["selector_errors"]),
        key,
    )
    d.check(
        (int(raw[:96], 2) ^ int(original[:96], 2)).bit_count() == int(r["errors_96"]),
        key,
    )
    d.check(all(math.isfinite(float(r[k])) and float(r[k]) >= 0 for k in d.SCORES), key)
    if state == "not-detected":
        d.check(
            not any(
                r[k]
                for k in (
                    *d.BCH,
                    "observed_payload",
                    "observed_scheme",
                    "observed_kind",
                    "observed_id_json",
                    "rejection",
                )
            ),
            key,
        )
        return
    seen = r["observed_scheme"]
    used, limit = int(r["corrected_bits"]), int(r["correction_capacity"])
    d.check(
        0 <= used == int(r["reencoding_distance"]) <= limit == d.CAP[seen]
        and used / limit == float(r["ecc_utilization"]),
        key,
    )
    d.check(
        seen == d.SCHEMES[int(raw[-2:], 2)]
        and len(r["observed_payload"]) == 96 - 7 * limit,
        key,
    )
    conflict = raw[-2:] != r["observed_payload"][:2]
    d.check(conflict == (r["rejection"] == "ECC scheme selector mismatch"), key)
    if state == "incompatible":
        d.check(
            bool(r["rejection"]) and not (r["observed_kind"] or r["observed_id_json"]),
            key,
        )
        return
    d.check(
        not r["rejection"]
        and r["observed_kind"] in d.KINDS
        and bool(json.loads(r["observed_id_json"])),
        key,
    )
    equal = (
        r["expected_kind"] == r["observed_kind"]
        and r["expected_id_json"] == r["observed_id_json"]
    )
    d.check(
        (state == "correct")
        == equal
        == (sch == seen and original.startswith(r["observed_payload"])),
        key,
    )
    if equal:
        d.check(used == int(r["errors_96"]) and int(r["selector_errors"]) == 0, key)


def accident(r: d.Row) -> str:
    if r["observed_scheme"] != r["expected_scheme"]:
        return "scheme"
    if r["observed_kind"] != r["expected_kind"]:
        return "type"
    return "value"


def track(counts: Counts, row: d.Row) -> None:
    status = row["status"]
    counts[status] += 1
    counts["files"] += 1
    counts["errors"] += int(row["errors_96"])
    counts["bad_upper"] += row["upper_bits"] != "00"
    counts["selector_changed"] += row["selector_errors"] != "0"
    if status == "not-detected":
        return
    counts["detected"] += 1
    counts["wrong_scheme"] += row["observed_scheme"] != row["expected_scheme"]
    counts["conflict"] += row["observed_payload"][:2] != row["raw_bits"][-2:]
    counts["distance"] += int(row["reencoding_distance"])
    counts["saturated"] += row["corrected_bits"] == row["correction_capacity"]
    if status not in ACCEPTED:
        return
    for policy in rejections(row):
        counts[policy + status] += 1
    if status == "wrong-id":
        counts[accident(row)] += 1


def outcomes(c: Counts) -> Record:
    d.check(
        sum(c[s] for s in STATES) == c["files"]
        and c["wrong-id"] == sum(c[k] for k in ("scheme", "type", "value")),
        c,
    )
    return dict(
        files=c["files"],
        undetected=c["not-detected"],
        incompatible=c["incompatible"],
        correct=c["correct"],
        wrong=c["wrong-id"],
        changed_scheme=c["scheme"],
        changed_type=c["type"],
        changed_value_only=c["value"],
        nonzero_upper=c["bad_upper"],
        selector_changed=c["selector_changed"],
        detected=c["detected"],
        detected_different_scheme=c["wrong_scheme"],
        protected_selector_conflict=c["conflict"],
        full_capacity=c["saturated"],
        total_original_errors=c["errors"],
        total_distance=c["distance"],
    )


def policy_counts(c: Counts, policy: str) -> Record:
    lost = c[policy + "correct"]
    caught = c[policy + "wrong-id"]
    correct = c["correct"] - lost
    wrong = c["wrong-id"] - caught
    return dict(
        policy=policy,
        correct_lost=lost,
        correct_kept=correct,
        wrong_removed=caught,
        wrong_kept=wrong,
        accepted_kept=correct + wrong,
    )


def rules_table(c: Counts) -> str:
    rows = []
    for policy, label in zip(POLICIES, LABELS, strict=True):
        z = policy_counts(c, policy)
        rows.append(
            [
                label,
                z["correct_lost"],
                rate(z["correct_lost"], c["correct"]),
                z["wrong_removed"],
                rate(z["wrong_removed"], c["wrong-id"]),
                z["wrong_kept"],
                rate(z["wrong_kept"], z["accepted_kept"]),
            ]
        )
    return table(
        "Policy|Correct lost|% correct lost|Wrong caught|% wrong caught|Wrong kept|Wrong / kept",
        rows,
    )


def quality_table(groups: dict[str, Counts]) -> str:
    rows = []
    for q in (*d.FORMATS, "all"):
        c = groups[q]
        rows.append(
            [
                name(q),
                c["files"],
                c["not-detected"],
                c["incompatible"],
                c["correct"],
                c["wrong-id"],
                c["eithercorrect"],
                rate(c["eithercorrect"], c["correct"]),
                c["wrong-id"] - c["eitherwrong-id"],
            ]
        )
    return table(
        "Encoding|Files|No detection|Incompatible|Correct|Wrong ID|Correct lost|% lost|Wrong kept",
        rows,
    )


EXTRA = ("png_status", "change", "reject_upper", "reject_full", "reject_either")


def wrong_case(r: d.Row, png: str) -> Record:
    failed = rejections(r)
    return dict(
        **r,
        png_status=png,
        change=accident(r),
        reject_upper=int("upper" in failed),
        reject_full=int("full" in failed),
        reject_either=int("either" in failed),
    )


def catalog(kind: str, wrong: list[Record]) -> str:
    text = [
        f"# {kind} wrong IDs",
        "[Type report](README.md) | [Case data](wrong.csv)",
        "Expected and recovered values are JSON strings. Errors compare the original 96 protected positions with the model decisions. Distance compares those decisions with the recovered codeword. A retained row passes both proposed checks. The version field contains all four raw bits.",
    ]
    for fmt in d.FORMATS:
        cases = [x for x in wrong if x["format"] == fmt]
        if not cases:
            continue
        text += [
            f"## {name(fmt)}",
            table(
                "Seed|Embedded ECC|Expected|Recovered type|Recovered ID|Version|Errors|Distance / limit|Retained",
                (
                    [
                        r["seed"],
                        r["expected_scheme"],
                        code(r["expected_id_json"]),
                        r["observed_kind"],
                        code(r["observed_id_json"]),
                        code(r["raw_bits"][96:]),
                        r["errors_96"],
                        r["reencoding_distance"] + "/" + r["correction_capacity"],
                        "no" if r["reject_either"] else "yes",
                    ]
                    for r in cases
                ),
                6,
            ),
        ]
    if not wrong:
        text.append("No wrong IDs passed validation.")
    return "\n\n".join(text) + "\n"


def type_report(output: Path, kind: str) -> None:
    folder = output / kind
    results: dict[tuple[str, str, str, str], Counts] = defaultdict(Counter)
    rejections_by_reason: Counts = Counter()
    corrections: Counter[tuple[str, ...]] = Counter()
    wrong = []
    png_status = {}
    hashes = set()
    for scheme in d.cells(kind):
        for r in cell_rows(folder / scheme, kind, scheme):
            validate(r)
            seed, fmt = r["seed"], r["format"]
            if fmt == "png":
                d.check(seed not in png_status, seed)
                png_status[seed] = r["status"]
            d.check(r["file_sha256"] not in hashes, seed)
            hashes.add(r["file_sha256"])
            if r["status"] == "wrong-id":
                wrong.append(wrong_case(r, png_status[seed]))
            if r["status"] == "incompatible":
                rejections_by_reason[r["rejection"]] += 1
            if r["status"] != "not-detected":
                corrections[
                    (
                        fmt,
                        scheme,
                        r["observed_scheme"],
                        r["status"],
                        r["corrected_bits"],
                        r["correction_capacity"],
                        r["reencoding_distance"],
                    )
                ] += 1
            for focus in ("all", "verified"):
                if focus == "verified" and (
                    fmt == "png" or png_status[seed] != "correct"
                ):
                    continue
                for k in (fmt, "all"):
                    for dim, val in (
                        ("all", "all"),
                        ("scheme", scheme),
                        ("family", r["family"]),
                    ):
                        track(results[(focus, dim, val, k)], r)
    d.check(len(png_status) == d.N and len(hashes) == d.N * 8, kind)
    groups = {q: results["all", "all", "all", q] for q in GROUPS}
    allc = groups["all"]
    vc = results["verified", "all", "all", "all"]
    d.check(
        vc["files"] == groups["png"]["correct"] * 7
        and all(groups[q]["files"] == d.N for q in d.FORMATS),
        kind,
    )
    for family in d.FAMILIES:
        d.check(results["all", "family", family, "all"]["files"] == d.N * 2, family)
    summary = []
    filters = []
    for (scope, dim, val, fmt), c in sorted(results.items()):
        key = dict(scope=scope, dimension=dim, group=val, format=fmt)
        summary.append(dict(**key, **outcomes(c)))
        for p in POLICIES:
            filters.append(dict(**key, **policy_counts(c, p)))
    write(folder / "outcomes.csv", summary)
    write(folder / "filters.csv", filters)
    write(folder / "wrong.csv", wrong, (*d.HEADER, *EXTRA))
    write(
        folder / "corrections.csv",
        (
            dict(
                format=q,
                embedded_scheme=a,
                selected_scheme=b,
                status=state,
                corrections=k,
                capacity=cap,
                distance=dist,
                files=cnt,
            )
            for (q, a, b, state, k, cap, dist), cnt in sorted(corrections.items())
        ),
    )
    d.atomic(folder / "cases.md", catalog(kind, wrong).encode("utf8"))
    n = allc["wrong-id"]
    left = n - allc["eitherwrong-id"]
    count = len({r["seed"] for r in wrong})
    desc = f"**{kind} produced {n:,} wrong IDs from {count:,} source images.** Of {allc['correct']:,} correct reads, the combined check would discard {allc['eithercorrect']:,} ({rate(allc['eithercorrect'], allc['correct'])}). It would leave {left:,} wrong IDs."
    links = " | ".join(f"[{k}]({k}/)" for k in d.cells(kind))
    sections = [
        f"# Recovery of {kind} identifiers",
        "[Protocol](../plan/FEATURE-SPEC.md) | [Wrong IDs](cases.md) | [Case data](wrong.csv) | [Tool instructions](../../../../../tools/recovery/README.md)",
        desc,
        "## Recovery by encoding",
        "Model P embedded one ID in each of 10,240 fresh sources at strength 1.5. The PNG and seven JPEGs came from the same marked pixels. Each row counts files. Correct means an exact match of payload, scheme, type and value. Wrong IDs passed validation. The last three columns apply the combined rule after validation. A dash indicates an undefined rate.",
        quality_table(groups),
        "## Cost of extra checks",
        "The upper-bit rule rejects a raw version field outside 0000 through 0011. The capacity rule rejects a read using every available BCH correction. The combined rule rejects a read meeting either condition. The percentage of wrong IDs kept uses all remaining accepted reads as its denominator.",
        rules_table(allc),
        "### JPEGs from correctly recovered PNGs",
        f"Restricting the cohort to {groups['png']['correct']:,} correct PNGs before any extra check gives {vc['files']:,} JPEG observations. The PNG itself is excluded.",
        rules_table(vc),
        table(
            "Quality|Files|Correct|Wrong IDs|Correct lost|Wrong kept",
            (
                [
                    name(q),
                    c["files"],
                    c["correct"],
                    c["wrong-id"],
                    c["eithercorrect"],
                    c["wrong-id"] - c["eitherwrong-id"],
                ]
                for q in d.FORMATS[1:]
                for c in [results["verified", "all", "all", q]]
            ),
        ),
        "## Where failures occur",
        table(
            "Embedded scheme or family|Files|Correct|Wrong IDs|Incompatible|No detection|Correct lost|Wrong kept",
            (
                [
                    val,
                    c["files"],
                    c["correct"],
                    c["wrong-id"],
                    c["incompatible"],
                    c["not-detected"],
                    c["eithercorrect"],
                    c["wrong-id"] - c["eitherwrong-id"],
                ]
                for dim, vals in (("scheme", d.cells(kind)), ("family", d.FAMILIES))
                for val in vals
                for c in [results["all", dim, val, "all"]]
            ),
        ),
        "Scheme and family are separate views of the same files. The final two columns apply the combined rule.",
        f"Of {n:,} wrong IDs, {allc['scheme']:,} changed scheme, {allc['type']:,} kept the scheme but changed type and {allc['value']:,} changed only the value. Across all {allc['detected']:,} Adobe detections, {allc['wrong_scheme']:,} selected a different scheme from the embedding and {allc['conflict']:,} disagreed with the recovered protected selector. These conditions can overlap.",
        "### First failing checks",
        table("Rejection reason|Files", sorted(rejections_by_reason.items())),
        "## Reproduction and limits",
        f"Verified packet replay for all 81,920 files and regenerated all {n:,} wrong acceptances. All reported distances equal the number of corrections and lie within the selected scheme's limit. A plausible distance alone cannot identify the original codeword.",
        f"Raw blocks and audit records are grouped by scheme.\n\n{links}",
        "[Outcomes and bit counts](outcomes.csv) | [Policy counts](filters.csv) | [Correction counts and distances](corrections.csv)",
        "Only the prescribed synthetic sources, lengths, character sets, model and JPEG settings are represented. Files sharing a seed are paired. All filters are retrospective. The production reader is unchanged.",
    ]
    d.atomic(folder / "README.md", ("\n\n".join(sections) + "\n").encode("utf8"))
    print(kind, outcomes(allc), policy_counts(allc, "either"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("kind", choices=d.KINDS)
    args = parser.parse_args()
    type_report(args.output, args.kind)


if __name__ == "__main__":
    main()
