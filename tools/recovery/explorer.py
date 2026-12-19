"""Embed counts and wrong-ID examples in an offline HTML template."""

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import analysis as a
import design as d

KEYS = {
    "seed": "seed",
    "k": "expected_kind",
    "s": "expected_scheme",
    "f": "family",
    "q": "format",
    "id": "expected_id_json",
    "got": "observed_id_json",
    "kind": "observed_kind",
    "ecc": "observed_scheme",
    "ref": "expected_100",
    "raw": "raw_bits",
    "err": "errors_96",
    "used": "corrected_bits",
    "limit": "correction_capacity",
    "png": "png_status",
}


def case(row: a.Record) -> a.Record:
    return dict(
        mask=int(row["reject_upper"]) + 2 * int(row["reject_full"]),
        **{k: row[v] for k, v in KEYS.items()},
    )


def render(
    folder: Path,
    dimensions: Sequence[str],
    outcomes: list[a.Record],
    policies: list[a.Record],
    controls: list[a.Record],
    wrong: list[a.Record],
) -> None:
    def key(row: a.Record) -> str:
        return "/".join(row[k] for k in dimensions)

    fields = ("files", "sources", "correct", "wrong", "undetected", "incompatible")
    rules = ("correct_lost", "wrong_removed", "wrong_sources_kept")
    lookup = {(key(r), r["policy"]): r for r in policies}
    groups = []
    for r in outcomes:
        label = key(r)
        counts = [r[k] for k in fields]
        for p in a.POLICIES:
            counts.extend(lookup[label, p][k] for k in rules)
        groups.append([label, *counts])

    control: dict[str, list[int]] = {}
    for q in a.GROUPS:
        by_rule = {r["policy"]: r for r in controls if r["format"] == q}
        raw = by_rule["none"]
        control[q] = [
            raw["files"],
            raw["detected"],
            *(by_rule[p]["false_kept"] for p in a.POLICIES),
        ]

    data = dict(groups=groups, control=control, wrong=[case(r) for r in wrong])
    d.atomic(folder / "TrustMarkID-recovery.html", page(data))


def page(data: dict[str, Any]) -> bytes:
    template = Path(__file__).with_suffix(".html").read_text(encoding="utf8")
    d.check(template.count("__STUDY_DATA__") == 1, "missing report data marker")
    raw = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace(
        "<", r"\u003c"
    )
    return template.replace("__STUDY_DATA__", raw).encode("utf8")
