"""Replay all BCH decisions and optionally regenerate every wrong read for the CLI."""

from __future__ import annotations

import argparse
import contextlib
import csv
import hashlib
import io
import json
import math
import tempfile
from importlib.metadata import distribution
from pathlib import Path
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from trustmark.datalayer import DataLayer

import numpy as np
from experiment import (
    FAMILIES,
    HEADER,
    PER_SCHEME,
    PIN,
    QUALITIES,
    RUNS,
    EncodingPlan,
    ModelP,
    Scheme,
    base,
    generator,
    save,
    schedule,
)

from tmid.cli import main as cli
from tmid.codec import PayloadError, unpack

Row = dict[str, str]
SCHEMES = tuple(Scheme)
LIMITS = (8, 5, 4, 3)
SCORES = ("mean_abs_logit", "p10_abs_logit", "schema_min_abs_logit")
BCH = ("corrected_bits", "correction_capacity", "reencoding_distance")


def check(test: bool, where: object) -> None:
    if not test:
        raise ValueError(where)


def packet(layer: DataLayer, payload: str) -> str:
    encoded = layer.encode_binary([payload])[0]
    return "".join(str(int(x)) for x in encoded)


def replay(
    row: Row,
    entry: EncodingPlan,
    decoder: DataLayer,
    encoders: list[DataLayer],
    reference: str,
) -> dict[str, int]:
    raw = row["raw_bits"]
    key = (row["seed"], row["format"])
    check(len(raw) == 100 and set(raw) <= {"0", "1"}, key)
    check(all(math.isfinite(float(row[k])) and float(row[k]) >= 0 for k in SCORES), key)
    check(row["expected_scheme"] == entry.scheme.name, key)
    check(row["expected_kind"] == entry.identifier.kind.name, key)
    check(row["expected_id"] == str(entry.identifier.value), key)
    check(
        len(reference) == 100 and reference[: entry.scheme.capacity] == entry.bits, key
    )
    check(int(reference[-2:], 2) == SCHEMES.index(entry.scheme), key)
    bits = list(map(int, raw))
    payload, detected, v = decoder.decode_bitstream(
        np.array([bits], dtype=np.int32), MODE="binary"
    )[0]
    data = dict(
        errors_96=sum(a != b for a, b in zip(raw[:96], reference[:96], strict=True)),
        errors_ss=sum(a != b for a, b in zip(raw[-2:], reference[-2:], strict=True)),
    )
    if not detected:
        check(row["status"] == "not-detected", key)
        check(
            not any(
                row[k]
                for k in (
                    *BCH,
                    "observed_payload",
                    "observed_scheme",
                    "observed_kind",
                    "observed_id_json",
                )
            ),
            key,
        )
        return data

    cap, _, _, engine, mode = decoder.raw_payload_split(bits)
    scheme = SCHEMES[v]
    check(mode == v == int(raw[-2:], 2) and cap == LIMITS[v], key)
    check(
        row["observed_scheme"] == scheme.name and row["observed_payload"] == payload,
        key,
    )
    check(int(row["corrected_bits"]) == len(engine.ECCstate.errloc), key)
    check(int(row["correction_capacity"]) == cap, key)
    recovered = (
        reference
        if entry.scheme == scheme and entry.bits == payload
        else packet(encoders[v], payload)
    )
    dist = sum(a != b for a, b in zip(raw[:96], recovered[:96], strict=True))
    check(
        dist == int(row["reencoding_distance"]) == int(row["corrected_bits"]) <= cap,
        key,
    )
    try:
        value = unpack(payload, scheme)
    except PayloadError:
        check(
            row["status"] == "incompatible"
            and not row["observed_kind"]
            and not row["observed_id_json"],
            key,
        )
        return data

    check(
        value.kind.name == row["observed_kind"]
        and str(value.value) == json.loads(row["observed_id_json"]),
        key,
    )
    correct = scheme == entry.scheme and entry.bits == payload
    check((value == entry.identifier) == correct, key)
    check(row["status"] == ("correct" if correct else "wrong-id"), key)
    if correct:
        check(data["errors_96"] == dist and not data["errors_ss"], key)
    elif not data["errors_ss"]:
        check(data["errors_96"] > cap, key)
    return data


def recheck(
    model: ModelP, index: int, entry: EncodingPlan, row: Row, path: Path
) -> None:
    key = (row["seed"], row["format"])
    with generator.make_source(index) as source:
        with model.encode(source, entry.bits, strength=1.5) as image:
            q = int(row["format"].split("-")[1]) if row["format"] != "PNG" else 0
            content = save(image, q)
    check(hashlib.sha256(content).hexdigest() == row["file_sha256"], key)
    dest = path.with_suffix(".jpg" if q else ".png")
    dest.write_bytes(content)
    with contextlib.redirect_stdout(io.StringIO()) as output:
        exit_code = cli(["read", "--stats", str(dest)])
    result = json.loads(output.getvalue())
    check(exit_code == 0 and result["status"] == "compatible", key)
    check(result["identifier"] == json.loads(row["observed_id_json"]), key)
    check(
        result["encoding"] == row["observed_kind"]
        and result["scheme"] == row["observed_scheme"],
        key,
    )
    check(all(result["stats"][k] == float(row[k]) for k in (*SCORES, *BCH)), key)
    check(
        result["stats"]["ecc_utilization"]
        == int(row["corrected_bits"]) / int(row["correction_capacity"]),
        key,
    )


def verify(
    runs: Path, run: int, items: dict[int, EncodingPlan], live: bool
) -> dict[str, Any]:
    from trustmark.datalayer import DataLayer

    decoder = DataLayer(100, verbose=False)
    encoders = [DataLayer(100, verbose=False, encoding_mode=i) for i in range(4)]
    fingerprints = {}
    wrong = []
    seen = set()
    with tempfile.TemporaryDirectory() as tmp:
        for mode, scheme in enumerate(SCHEMES):
            source = runs / f"run-{run:02}" / f"{scheme.name}.csv"
            fingerprints[source.name] = hashlib.sha256(source.read_bytes()).hexdigest()
            with source.open(encoding="ascii", newline="") as stream:
                data = csv.DictReader(stream)
                check(data.fieldnames == list(HEADER), source)
                rows = list(data)
            check(len(rows) == PER_SCHEME * len(QUALITIES), source)
            generator.SEED = base(run, mode)
            model = None
            for index in range(PER_SCHEME):
                seed = generator.SEED + index
                entry = items[seed]
                reference = packet(encoders[mode], entry.bits)
                for pos, quality in enumerate(QUALITIES):
                    r = rows[index * len(QUALITIES) + pos]
                    check(
                        int(r["seed"]) == seed and r["family"] == FAMILIES[index % 4],
                        seed,
                    )
                    check(
                        r["format"] == (f"JPEG-{quality}" if quality else "PNG"), seed
                    )
                    check(
                        len(r["file_sha256"]) == 64 and r["file_sha256"] not in seen,
                        seed,
                    )
                    seen.add(r["file_sha256"])
                    differences = replay(r, entry, decoder, encoders, reference)
                    if r["status"] != "wrong-id":
                        continue
                    if live:
                        if model is None:
                            model = ModelP(scheme=scheme)
                        recheck(model, index, entry, r, Path(tmp) / "read")
                    wrong.append({"seed": seed, "format": r["format"], **differences})
    return {
        "run": run,
        "sha256": fingerprints,
        "packets": len(seen),
        "cli_checks": len(wrong) if live else 0,
        "wrong": wrong,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    parser.add_argument(
        "output", type=Path, help="new directory for per-set JSON verification records"
    )
    parser.add_argument("--run", type=int, choices=range(1, RUNS + 1))
    parser.add_argument(
        "--cli", action="store_true", help="also regenerate and read all wrong IDs"
    )
    args = parser.parse_args()
    info = json.loads(distribution("trustmark").read_text("direct_url.json") or "{}")
    check(
        info.get("vcs_info", {}).get("commit_id") == PIN, "incorrect Adobe installation"
    )
    if args.cli:
        import torch

        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        torch.manual_seed(37)
    items = schedule()
    args.output.mkdir(exist_ok=True)
    for run in [args.run] if args.run else range(1, RUNS + 1):
        report = verify(args.runs, run, items, args.cli)
        with (args.output / f"run-{run:02}.json").open(
            "x", encoding="ascii", newline=""
        ) as out:
            json.dump(report, out, indent=2)
            out.write("\n")
        print(
            run,
            report["packets"],
            len(report["wrong"]),
            report["cli_checks"],
            flush=True,
        )


if __name__ == "__main__":
    main()
