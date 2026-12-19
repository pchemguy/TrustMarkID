"""Reclassify ten archived model P runs with the pinned Adobe BCH decoder."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from collections.abc import Iterator
from importlib.metadata import distribution
from pathlib import Path
from typing import Any

import numpy as np
from trustmark.datalayer import DataLayer

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent / "2026-12-19-02-independent-seeds" / "runs"
sys.path.insert(0, str(HERE.parents[4] / "tmid" / "src"))

from tmid.codec import PayloadError, Scheme, unpack  # noqa: E402
from tmid.model_p import Detection, _reencoding_distance  # noqa: E402
from tmid.operations import InspectionStatus, _classify  # noqa: E402

ADOBE = "4c60b9fdb4125fca3001f0803e6890a6b55371ac"
SCHEMES = (Scheme.BCH_SUPER, Scheme.BCH_5, Scheme.BCH_4, Scheme.BCH_3)
LIMITS = (8, 5, 4, 3)


Record = dict[str, Any]


def readings() -> Iterator[Record]:
    """Verify each complete log, then use only file identity and raw bits."""
    digest = hashlib.sha256((RUNS / "checks.csv").read_bytes()).hexdigest()
    if digest != "2d5fc71437c2f87019d68743af74ff7fd64e76d48560a3a1699b3c30f97ed6a8":
        raise ValueError("run inventory checksum mismatch")
    with (RUNS / "checks.csv").open(encoding="ascii", newline="") as src:
        inventory = list(csv.DictReader(src))
    if [int(m["run"]) for m in inventory] != list(range(1, 11)):
        raise ValueError("incomplete run inventory")
    hashes = set()
    pairs = set()
    for entry in inventory:
        run = int(entry["run"])
        raw = (RUNS / f"run-{run:02d}" / "readings.jsonl").read_bytes()
        if hashlib.sha256(raw).hexdigest() != entry["readings_sha256"]:
            raise ValueError(f"run {run} checksum mismatch")
        for line in raw.splitlines():
            row = json.loads(line)
            key = (row["seed"], row["format"])
            bits = row["raw_bits"]
            if (
                row["run"] != run
                or row["seed"] != int(entry["base_seed"]) + row["source"]
                or not 0 <= row["source"] < 1024
                or row["format"] not in ("PNG", "JPEG")
                or len(bits) != 100
                or set(bits) - set("01")
                or key in pairs
                or row["file_sha256"] in hashes
            ):
                raise ValueError(f"invalid input at {key}")
            pairs.add(key)
            hashes.add(row["file_sha256"])
            yield row
    if len(pairs) != 20480 or len({seed for seed, _ in pairs}) != 10240:
        raise ValueError("expected 10240 PNG and JPEG pairs")


def rejection_detail(reason: str, payload: str, version: int) -> str:
    """Describe the first PayloadError, without evaluating subsequent checks."""
    field = payload[4:]
    if reason == "ECC scheme selector mismatch":
        return f"protected ss={payload[:2]}, observed selector={version:02b}"
    if reason == "incorrect integer width":
        return f"tt=01 with {len(field)} value bits, expected 36 or 64"
    if reason == "nonzero partial group":
        tail = field[len(field) // 6 * 6 :]
        return f"ASCII6 partial group {tail} must be all zeros"
    if reason == "missing or misaligned text terminator":
        width = {"00": 5, "11": 7}[payload[2:4]]
        end = field.rfind("1")
        if end < 0:
            return f"ASCII{width} has no end bit"
        if end == 0:
            return f"ASCII{width} has no character before the end bit"
        return (
            f"ASCII{width} has {end} bits before the last 1, not divisible by {width}"
        )
    return reason


def classify(payload: str, version: int) -> tuple[str, str, str, str, str]:
    scheme = SCHEMES[version]
    actual = _classify(Detection(True, payload, scheme))
    try:
        result = unpack(payload, scheme)
    except PayloadError as exc:
        if actual is not InspectionStatus.INCOMPATIBLE:
            raise ValueError("rejection does not match inspection") from exc
        reason = str(exc)
        return "rejected", "", "", reason, rejection_detail(reason, payload, version)
    if result != actual:
        raise ValueError("identifier does not match inspection")
    return "accepted", result.kind.name, json.dumps(str(result.value)), "", ""


def detections(sources: dict[int, Record]) -> Iterator[Record]:
    decoder = DataLayer(100, verbose=False)
    encoders = [DataLayer(100, verbose=False, encoding_mode=v) for v in range(4)]
    for row in readings():
        raw = row["raw_bits"]
        packet = list(map(int, raw))
        payload, hit, v = decoder.decode_bitstream(
            np.array([packet], dtype=np.int32), MODE="binary"
        )[0]
        source = sources.setdefault(
            row["seed"],
            {
                "run": row["run"],
                "seed": row["seed"],
                "source": row["source"],
                "family": row["family"],
                "PNG": "",
                "JPEG": "",
            },
        )
        if not hit:
            source[row["format"]] = "not-detected"
            continue
        scheme = SCHEMES[v]
        limit, data, ecc, engine, mode = decoder.raw_payload_split(packet)
        used = len(engine.ECCstate.errloc)
        ref = "".join(str(int(x)) for x in encoders[v].encode_binary([payload])[0])
        changes = [i for i in range(96) if raw[i] != ref[i]]
        distance = _reencoding_distance(packet, payload, scheme, v)
        if (
            mode != v
            or v != int(raw[-2:], 2)
            or limit != LIMITS[v]
            or len(data) != scheme.capacity
            or data + ecc != raw[:96]
            or len(payload) != scheme.capacity
            or ref[: scheme.capacity] != payload
            or len(changes) != distance
        ):
            raise ValueError((row["run"], row["file"]))
        decision, kind, identifier, reason, detail = classify(payload, v)
        source[row["format"]] = kind if kind else "rejected"
        payload_diff = sum(i < scheme.capacity for i in changes)
        yield dict(
            run=row["run"],
            seed=row["seed"],
            file=row["file"],
            format=row["format"],
            family=row["family"],
            scheme=scheme.name,
            decision=decision,
            matched_type=kind,
            identifier_json=identifier,
            rejection=reason,
            detail=detail,
            reencoding_distance=distance,
            correction_capacity=limit,
            corrected_bits=used,
            ecc_utilization=used / limit,
            payload_differences=payload_diff,
            ecc_differences=distance - payload_diff,
            positions_0_based=" ".join(map(str, changes)),
            version_bits=raw[96:],
            selector=raw[98:],
            protected_ss=payload[:2],
            type_bits=payload[2:4],
            payload_bits=payload,
            observed_96=raw[:96],
            reencoded_96=ref[:96],
        )


def run_totals(rows: list[Record]) -> Iterator[Record]:
    for run in range(1, 11):
        hits = [r for r in rows if r["run"] == run]
        accepted = [r for r in hits if r["decision"] == "accepted"]
        yield dict(
            run=run,
            sources=1024,
            files=2048,
            png_detected=sum(r["format"] == "PNG" for r in hits),
            jpeg_detected=sum(r["format"] == "JPEG" for r in hits),
            png_accepted=sum(r["format"] == "PNG" for r in accepted),
            jpeg_accepted=sum(r["format"] == "JPEG" for r in accepted),
            detected_files=len(hits),
            rejected_files=len(hits) - len(accepted),
            accepted_files=len(accepted),
            detected_sources=len({r["seed"] for r in hits}),
            accepted_sources=len({r["seed"] for r in accepted}),
        )


def save(path: Path, records: list[Record]) -> None:
    with path.open("x", newline="", encoding="utf-8") as dst:
        out = csv.DictWriter(dst, fieldnames=list(records[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(records)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory for CSV evidence")
    output = parser.parse_args().output
    metadata = json.loads(
        distribution("trustmark").read_text("direct_url.json") or "{}"
    )
    if metadata.get("vcs_info", {}).get("commit_id") != ADOBE:
        parser.error("install the pinned Adobe Git revision before replay")
    sources: dict[int, Record] = {}
    rows = list(detections(sources))
    accepted = [r for r in rows if r["decision"] == "accepted"]
    rejected = [r for r in rows if r["decision"] == "rejected"]
    output.mkdir(parents=True, exist_ok=False)
    for name, items in (
        ("detections", rows),
        ("accepted", accepted),
        ("rejected", rejected),
        ("runs", list(run_totals(rows))),
        ("sources", list(sources.values())),
    ):
        save(output / f"{name}.csv", items)
    print(f"{len(rows)} detections, {len(accepted)} accepted, {len(rejected)} rejected")
    print("Matched types", Counter(r["matched_type"] for r in accepted))
    print("First failing checks", Counter(r["rejection"] for r in rejected))
    print(
        "Unique sources",
        len({r["seed"] for r in rows}),
        len({r["seed"] for r in accepted}),
    )
    print(
        "Differences and limits",
        Counter((r["reencoding_distance"], r["correction_capacity"]) for r in rows),
    )


if __name__ == "__main__":
    main()
