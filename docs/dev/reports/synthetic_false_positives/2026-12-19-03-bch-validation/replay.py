"""Compare Adobe's Python BCH decoders on archived hard decisions."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib
import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[4] / "tmid/src"))
from tmid.codec import PayloadError, Scheme, unpack  # noqa: E402

REVISIONS = {
    "released": "4a1a3ce97b3f81bb00b73bed4512038171508f87",
    "corrected": "4c60b9fdb4125fca3001f0803e6890a6b55371ac",
}
SETS = {"01-fixed-seed": 1, "02-independent-seeds": 10}


def load_decoders(repo: Path, work: Path) -> dict[str, Any]:
    """Load only the pinned data layer and BCH modules from each Git tree."""
    sys.path.insert(0, str(work))
    result = {}
    for label, revision in REVISIONS.items():
        folder = work / label
        folder.mkdir()
        (folder / "__init__.py").touch()
        for module in ("bchecc", "datalayer"):
            data = subprocess.check_output(
                [
                    "git",
                    "--no-replace-objects",
                    "-C",
                    str(repo),
                    "show",
                    f"{revision}:python/trustmark/{module}.py",
                ]
            )
            (folder / f"{module}.py").write_bytes(data)
        result[label] = importlib.import_module(f"{label}.datalayer").DataLayer
    return result


def compatible(payload: str, version: int) -> bool:
    try:
        unpack(payload, Scheme[("BCH_SUPER", "BCH_5", "BCH_4", "BCH_3")[version]])
    except PayloadError:
        return False
    return True


def replay(
    source: Path, sets: int, layers: dict[str, Any], changes: csv.DictWriter
) -> dict[str, int]:
    decoders = {name: cls(100, verbose=False) for name, cls in layers.items()}
    encoders = [
        layers["released"](100, verbose=False, encoding_mode=v) for v in range(4)
    ]
    counts: Counter[str] = Counter()
    with (source / "checks.csv").open(newline="", encoding="ascii") as handle:
        inventory = list(csv.DictReader(handle))
    for n in range(1, sets + 1):
        path = source / f"run-{n:02d}" / "readings.jsonl"
        raw = path.read_bytes()
        if (
            hashlib.sha256(raw).hexdigest() != inventory[n - 1]["readings_sha256"]
            or len(raw.splitlines()) != 2048
        ):
            raise ValueError(path)
        for line in raw.splitlines():
            row = json.loads(line)
            bits = row["raw_bits"]
            packet = np.array([list(map(int, bits))], dtype=np.int32)
            old, new = (
                layer.decode_bitstream(packet, MODE="binary")[0]
                for layer in decoders.values()
            )
            counts["files"] += 1
            payload, hit, v = old
            if hit != row["adobe"] or (new[1] and new != old):
                raise ValueError((path, row["file"]))
            if not hit:
                continue
            accepted = compatible(payload, v)
            if payload != row["payload"] or accepted != (row["status"] == "compatible"):
                raise ValueError("baseline classification")
            counts["released_detections"] += 1
            counts["released_accepted"] += int(accepted)
            _, data, ecc, decoder, _ = decoders["released"].raw_payload_split(packet[0])
            locations = decoder.ECCstate.errloc
            encoded = "".join(
                str(int(b)) for b in encoders[v].encode_binary([payload])[0]
            )
            distance = sum(x != y for x, y in zip(bits[:96], encoded[:96], strict=True))
            if (len(locations), encoded, distance) != (
                row["corrected_bits"],
                row["reencoded"],
                row["protected_distance"],
            ):
                raise ValueError("baseline evidence")
            if new[1]:
                other = decoders["corrected"].raw_payload_split(packet[0])[3]
                if distance != len(other.ECCstate.errloc) or distance != len(locations):
                    raise ValueError("inconsistent retained packet")
                counts["corrected_detections"] += 1
                counts["corrected_accepted"] += int(accepted)
                continue
            size = len(data)
            degree = decoder.ECCstate.elp.deg
            # BCH stores bit positions least-significant first inside each byte.
            in_padding = any(
                size <= (position ^ 7) < size + (-size % 8) for position in locations
            )
            if degree == 2 and not locations:
                reason = "two roots required, none found"
            elif in_padding:
                reason = "data alignment padding changed"
            else:
                raise ValueError("unexplained rejection")
            counts[reason] += 1
            changes.writerow(
                dict(
                    experiment=source.parent.name,
                    run=n,
                    file=row["file"],
                    previously_accepted=accepted,
                    scheme=row["scheme"],
                    reason=reason,
                    degree=degree,
                    corrections=len(locations),
                    distance=distance,
                    raw_payload=data,
                    recovered_payload=payload,
                    raw_ecc=ecc,
                    recomputed_ecc=encoded[size:96],
                )
            )
    return dict(counts)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "adobe", type=Path, help="Adobe TrustMark Git clone containing both revisions"
    )
    p.add_argument("output", type=Path, help="new evidence directory")
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    with (
        tempfile.TemporaryDirectory() as temp,
        (args.output / "changes.csv").open("x", newline="", encoding="ascii") as handle,
    ):
        layers = load_decoders(args.adobe, Path(temp))
        fields = "experiment run file previously_accepted scheme reason degree corrections distance raw_payload recovered_payload raw_ecc recomputed_ecc".split()
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        results = {
            k: replay(ROOT.parent / f"2026-12-19-{k}" / "runs", n, layers, writer)
            for k, n in SETS.items()
        }
    report = dict(adobe=REVISIONS, results=results)
    (args.output / "results.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="ascii"
    )


if __name__ == "__main__":
    main()
