"""Replay every raw model decision and explain all Adobe detections."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np
from reread import BCH, SCORES, records
from scan import FAMILIES, HERE, PIN, QUALITIES, SEED, N, adobe, check, label
from trustmark.datalayer import DataLayer

# Keep the first-failing-check interpretation identical to report 04.
sys.path.insert(0, str(HERE.parent / "2026-12-19-04-detection-audit"))
from replay import ADOBE, LIMITS, SCHEMES, classify  # noqa: E402

Record = dict[str, Any]
CANDIDATES = {"00": "ASCII5", "10": "ASCII6", "11": "ASCII7"}
INTEGERS = ("UInt36", "Invalid 57-bit integer", "UInt64", "Invalid 71-bit integer")
REASONS = {
    "invalid protected bit string": "binary frame",
    "ECC scheme selector mismatch": "selector mismatch",
    "incorrect integer width": "integer width",
    "nonzero partial group": "ASCII6 padding",
    "empty ASCII6 value": "ASCII6 empty",
}


def reason_key(reason: str, candidate: str) -> str:
    if not reason:
        return ""
    if reason == "missing or misaligned text terminator":
        check(candidate in ("ASCII5", "ASCII7"), candidate)
        return candidate + " terminator"
    return REASONS[reason]


def interpret(
    q: int, row: dict[str, str], decoder: DataLayer, encoders: list[DataLayer]
) -> Record | None:
    seed = int(row["seed"])
    key = (seed, q)
    bits = row["raw_bits"]
    check(row["family"] == FAMILIES[(seed - SEED) % 4], key)
    check(len(bits) == 100 and set(bits) <= {"0", "1"}, key)
    check(all(math.isfinite(float(row[k])) and float(row[k]) >= 0 for k in SCORES), key)
    packet = list(map(int, bits))
    payload, detected, version = decoder.decode_bitstream(
        np.array([packet], dtype=np.int32), MODE="binary"
    )[0]
    if not detected:
        check(row["status"] == "not-detected", key)
        check(not any(row[k] for k in ("scheme", "kind", "identifier_json", *BCH)), key)
        return None
    scheme = SCHEMES[version]
    limit, data, ecc, engine, mode = decoder.raw_payload_split(packet)
    used = len(engine.ECCstate.errloc)
    check(row["scheme"] == scheme.name and mode == version == int(bits[-2:], 2), key)
    check(
        int(row["corrected_bits"]) == used
        and int(row["correction_capacity"]) == limit == LIMITS[version],
        key,
    )
    check(data + ecc == bits[:96] and len(data) == len(payload) == scheme.capacity, key)
    ref = "".join(str(int(v)) for v in encoders[version].encode_binary([payload])[0])
    check(ref[: scheme.capacity] == payload and ref[96:] == "00" + bits[98:], key)
    diff = [i for i in range(96) if bits[i] != ref[i]]
    check(len(diff) == int(row["reencoding_distance"]), key)
    pd = sum(pos < scheme.capacity for pos in diff)
    status, kind, identifier, reason, detail = classify(payload, version)
    check(
        (status, kind, identifier)
        == (row["status"], row["kind"], row["identifier_json"]),
        key,
    )
    ss, tt = payload[:2], payload[2:4]
    high, low = bits[96:98], bits[98:]
    mismatch = sum(a != b for a, b in zip(ss, low, strict=True))
    candidate = INTEGERS[version] if tt == "01" else CANDIDATES[tt]
    check(bool(mismatch) == (reason == "ECC scheme selector mismatch"), key)
    check(status == "rejected" or candidate == kind, key)
    return dict(
        seed=seed,
        format=label(q),
        family=row["family"],
        decision=status,
        reason=reason_key(reason, candidate),
        version_bits=bits[96:],
        upper_bits=high,
        selector=low,
        scheme=scheme.name,
        protected_ss=ss,
        protected_scheme=SCHEMES[int(ss, 2)].name,
        noncanonical=int(high != "00"),
        selector_mismatch=int(mismatch > 0),
        both=int(high != "00" and mismatch > 0),
        differs_from_00ss=int(bits[96:] != "00" + ss),
        selector_difference_bits=mismatch,
        version_difference_bits=high.count("1") + mismatch,
        type_bits=tt,
        candidate_type=candidate,
        matched_type=kind,
        identifier_json=identifier,
        corrected_bits=used,
        correction_capacity=limit,
        ecc_utilization=used / limit,
        reencoding_distance=len(diff),
        payload_differences=pd,
        ecc_differences=len(diff) - pd,
        positions_0_based=" ".join(map(str, diff)),
        payload_bits=payload,
        observed_96=bits[:96],
        reencoded_96=ref[:96],
        rejection=reason,
        detail=detail,
        **{k: row[k] for k in SCORES},
    )


def write(path: Path, rows: list[Record]) -> None:
    with path.open("x", encoding="utf8", newline="") as dst:
        out = csv.DictWriter(dst, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    parser.add_argument(
        "output", type=Path, help="new directory for detections and source outcomes"
    )
    args = parser.parse_args()
    adobe()
    env = json.loads((args.observations / "environment.json").read_bytes())
    check(
        PIN == ADOBE == env["adobe_commit"]
        and env["sources"] == N
        and env["first_seed"] == SEED,
        "unexpected experiment",
    )
    decoder = DataLayer(100, verbose=False)
    encoders = [DataLayer(100, verbose=False, encoding_mode=i) for i in range(4)]
    detections = []
    sources: dict[str, Record] = {}
    hashes = set()
    for q, row in records(args.observations):
        seed = row["seed"]
        check(
            len(row["file_sha256"]) == 64 and row["file_sha256"] not in hashes,
            (seed, q),
        )
        hashes.add(row["file_sha256"])
        source = sources.setdefault(
            seed, dict(seed=seed, family=row["family"], detected=0, accepted=0)
        )
        hit = interpret(q, row, decoder, encoders)
        source[label(q)] = row["status"]
        if hit:
            detections.append(hit)
            source["detected"] += 1
            source["accepted"] += int(hit["decision"] == "accepted")
    check(
        len(sources) == N and len(hashes) == N * len(QUALITIES),
        "incorrect input totals",
    )
    args.output.mkdir()
    write(args.output / "detections.csv", detections)
    write(args.output / "sources.csv", list(sources.values()))
    print(
        len(hashes),
        "files",
        len(detections),
        "detections",
        sum(r["accepted"] for r in sources.values()),
        "accepted",
    )


if __name__ == "__main__":
    main()
