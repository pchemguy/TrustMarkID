"""Compare matched recovery runs and the separate unmarked control offline."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from itertools import combinations, product
from pathlib import Path

import analysis as a
import design as d
import explorer

Record = a.Record
Pair = tuple[int, str]
Key = tuple[str, str, str, str, str]
DIMS = ("scope", "kind", "scheme", "family", "format")
TEXT = d.KINDS[2:]


def fraction(n: int, total: int) -> str:
    return f"{n / total:.8f}" if total else ""


@dataclass
class Group:
    counts: a.Counts = field(default_factory=Counter)
    sources: int = 0
    wrong: dict[str, int] = field(default_factory=dict)

    def add(self, row: d.Row, bit: int) -> None:
        """Use one bit per original seed, so a source counts once in a union."""
        a.track(self.counts, row)
        self.sources |= bit
        if row["status"] == "wrong-id":
            failed = a.rejections(row)
            for policy in a.POLICIES:
                if policy not in failed:
                    self.wrong[policy] = self.wrong.get(policy, 0) | bit

    def include(self, other: Group) -> None:
        self.counts.update(other.counts)
        self.sources |= other.sources
        for policy, bits in other.wrong.items():
            self.wrong[policy] = self.wrong.get(policy, 0) | bits

    def policy(self, policy: str) -> Record:
        p = a.policy_counts(self.counts, policy)
        return dict(
            **p,
            wrong_sources_kept=self.wrong.get(policy, 0).bit_count(),
            correct_loss_rate=fraction(p["correct_lost"], self.counts["correct"]),
            wrong_removal_rate=fraction(p["wrong_removed"], self.counts["wrong-id"]),
            wrong_share_kept=fraction(p["wrong_kept"], p["accepted_kept"]),
            wrong_per_attempt=fraction(p["wrong_kept"], self.counts["files"]),
        )


def paired(
    readings: Mapping[Pair, Sequence[str]], assignment: Sequence[str]
) -> Iterator[Record]:
    """Use the intersection of the two successful PNG cohorts for paired JPEGs."""
    counts: dict[Key, a.Counts] = defaultdict(Counter)
    for (idx, fmt), outcomes in readings.items():
        d.check(
            len(outcomes) == len(TEXT) and all(s in a.STATES for s in outcomes),
            (idx, fmt),
        )
        png = readings[idx, "png"]
        for i, j in combinations(range(3), 2):
            scopes = ["all"]
            if fmt != "png" and png[i] == png[j] == "correct":
                scopes.append("verified")
            for scope, scheme, quality in product(
                scopes, ("all", assignment[idx]), ("all", fmt)
            ):
                c = counts[scope, TEXT[i], TEXT[j], scheme, quality]
                c["pairs"] += 1
                for state, suffix in (("correct", "correct"), ("wrong-id", "wrong")):
                    left, right = outcomes[i] == state, outcomes[j] == state
                    c["both_" + suffix] += left and right
                    c["left_only_" + suffix] += left and not right
                    c["right_only_" + suffix] += right and not left
                    c["neither_" + suffix] += not left and not right
    for (scope, lhs, rhs, scheme, fmt), c in sorted(counts.items()):
        yield dict(scope=scope, left=lhs, right=rhs, scheme=scheme, format=fmt, **c)


def control_policies(row: d.Row) -> tuple[str, ...]:
    if row["status"] != "accepted":
        return ()
    failed = a.rejections(dict(row, upper_bits=row["raw_bits"][96:98]))
    return tuple(p for p in a.POLICIES if p not in failed)


def controls() -> Iterator[Record]:
    """Use the original unmarked records once. They have no true ID or scheme."""
    manifest = {
        name: digest
        for digest, name in (
            line.split("  ", 1)
            for line in (d.CONTROL / "SHA256SUMS.txt").read_text().splitlines()
        )
    }
    counts: dict[str, a.Counts] = defaultdict(Counter)
    sources: dict[tuple[str, str], set[int]] = defaultdict(set)
    for fmt in d.FORMATS:
        name = f"observations/{fmt}.csv"
        f = d.CONTROL / name
        d.check(d.sha(f.read_bytes()) == manifest[name], f)
        with f.open(encoding="ascii", newline="") as stream:
            for row, (seed, family, _, _) in zip(
                csv.DictReader(stream), d.controls(), strict=True
            ):
                state = row["status"]
                d.check(
                    state in ("not-detected", "rejected", "accepted")
                    and (row["seed"], row["family"]) == (str(seed), family)
                    and len(row["raw_bits"]) == 100,
                    (fmt, seed),
                )
                detected = state != "not-detected"
                if detected:
                    d.check(
                        int(row["corrected_bits"])
                        == int(row["reencoding_distance"])
                        <= int(row["correction_capacity"])
                        == d.CAP[row["scheme"]],
                        (fmt, seed),
                    )
                kept = control_policies(row)
                for q in (fmt, "all"):
                    c = counts[q]
                    c["files"] += 1
                    c["detected"] += detected
                    c["rejected"] += state == "rejected"
                    if detected:
                        sources[q, "detected"].add(seed)
                    for p in kept:
                        c[p] += 1
                        sources[q, p].add(seed)
    for fmt in a.GROUPS:
        c = counts[fmt]
        d.check(c["none"] + c["rejected"] == c["detected"], fmt)
        for p in a.POLICIES:
            yield dict(
                format=fmt,
                policy=p,
                files=c["files"],
                detected=c["detected"],
                detected_sources=len(sources[fmt, "detected"]),
                rejected=c["rejected"],
                accepted=c["none"],
                removed=c["none"] - c[p],
                false_kept=c[p],
                false_sources=len(sources[fmt, p]),
                false_per_attempt=fraction(c[p], c["files"]),
            )


def rollup(cells: dict[Key, Group]) -> Iterator[tuple[Record, Group]]:
    groups: dict[Key, Group] = defaultdict(Group)
    for (scope, kind, scheme, family, fmt), group in cells.items():
        for t, s, f, q in product(
            ("all", kind), ("all", scheme), ("all", family), ("all", fmt)
        ):
            groups[scope, t, s, f, q].include(group)
    for key, g in sorted(groups.items()):
        yield dict(zip(DIMS, key, strict=True)), g


def build(root: Path, output: Path) -> None:
    cells: dict[Key, Group] = defaultdict(Group)
    corrections: Counter[tuple[str, ...]] = Counter()
    selectors: Counter[tuple[str, ...]] = Counter()
    wrong: list[Record] = []
    readings: dict[Pair, list[str]] = {}
    assignment = [s[-1] for s in d.controls()]
    hashes = set()
    control_env = json.loads((d.CONTROL / "observations/environment.json").read_bytes())
    for kind in d.KINDS:
        seen: dict[int, str] = {}
        start = len(wrong)
        for scheme in d.cells(kind):
            folder = root / kind / scheme
            meta = json.loads((folder / "environment.json").read_bytes())
            for field_name, source in (
                ("models", "model_files"),
                ("inputs", "inputs"),
                ("packages", "packages"),
                ("formats", "formats"),
                ("python", "python"),
            ):
                d.check(meta[field_name] == control_env[source], (folder, field_name))
            for row in a.cell_rows(folder, kind, scheme):
                a.validate(row)
                idx = int(row["seed"]) - d.FIRST
                fmt, status, family = row["format"], row["status"], row["family"]
                if fmt == "png":
                    d.check(idx not in seen, (kind, idx))
                    seen[idx] = status
                digest = row["file_sha256"]
                d.check(len(digest) == 64 and digest not in hashes, digest)
                hashes.add(digest)
                if kind in TEXT:
                    d.check(assignment[idx] == scheme, (kind, idx, scheme))
                    triple = readings.setdefault((idx, fmt), ["", "", ""])
                    d.check(not triple[TEXT.index(kind)], (idx, fmt, kind))
                    triple[TEXT.index(kind)] = status
                if status == "wrong-id":
                    wrong.append(a.wrong_case(row, seen[idx]))
                scopes = ["all"]
                if fmt != "png" and seen[idx] == "correct":
                    scopes.append("verified")
                for scope in scopes:
                    cells[scope, kind, scheme, family, fmt].add(row, 1 << idx)
                    selectors[
                        scope,
                        kind,
                        scheme,
                        fmt,
                        row["selector_errors"],
                        row["observed_scheme"],
                        status,
                    ] += 1
                    if status in a.ACCEPTED:
                        corrections[
                            scope,
                            kind,
                            scheme,
                            fmt,
                            row["observed_scheme"],
                            row["corrected_bits"],
                            row["correction_capacity"],
                            status,
                            str(int(row["upper_bits"] != "00")),
                        ] += 1
        d.check(len(seen) == d.N, kind)
        with (root / kind / "wrong.csv").open(encoding="utf8", newline="") as file:
            d.check(
                list(csv.DictReader(file))
                == [{k: str(v) for k, v in r.items()} for r in wrong[start:]],
                kind,
            )
    d.check(len(hashes) == d.N * len(d.FORMATS) * len(d.KINDS), "marked coverage")
    d.check(len(readings) == d.N * len(d.FORMATS), "paired coverage")
    outcomes = []
    policies: list[Record] = []
    for key, group in rollup(cells):
        outcomes.append(
            dict(**key, sources=group.sources.bit_count(), **a.outcomes(group.counts))
        )
        policies.extend(dict(**key, **group.policy(p)) for p in a.POLICIES)
    pairs = list(paired(readings, assignment))
    unmarked = list(controls())
    destination = output
    output = destination / "tables"
    output.mkdir(parents=True, exist_ok=True)
    a.write(output / "outcomes.csv", outcomes)
    a.write(output / "policies.csv", policies)
    a.write(output / "pairs.csv", pairs)
    a.write(output / "controls.csv", unmarked)
    for name, data, fields in [
        ("selectors", selectors, ("selector_errors", "selected_scheme", "status")),
        (
            "corrections",
            corrections,
            (
                "selected_scheme",
                "corrected_bits",
                "capacity",
                "status",
                "nonzero_upper",
            ),
        ),
    ]:
        keys = ("scope", "kind", "scheme", "format", *fields)
        a.write(
            output / (name + ".csv"),
            (
                dict(**dict(zip(keys, key, strict=True)), files=n)
                for key, n in sorted(data.items())
            ),
        )
    for name, cases in [
        ("wrong", wrong),
        ("survivors", [r for r in wrong if not r["reject_either"]]),
    ]:
        a.write(output / (name + ".csv"), cases, (*d.HEADER, *a.EXTRA))
    explorer.render(destination, DIMS, outcomes, policies, unmarked, wrong)
    print(
        f"Verified {len(hashes):,} reads, {len(readings):,} text triples and {len(wrong):,} wrong IDs."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.root, args.output)


if __name__ == "__main__":
    main()
