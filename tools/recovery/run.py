"""Record, audit and resume one type and ECC cell. See README.md."""

from __future__ import annotations

import argparse
import csv
import gzip
import io
import json
import math
import multiprocessing as mp
import os
import platform
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from importlib.metadata import distribution, version
from pathlib import Path
from typing import TYPE_CHECKING, Any

import design as d
import numpy as np
from PIL import Image

sys.path[:0] = [str(d.ROOT / "tools"), str(d.ROOT / "tmid/src")]
import generate_unmarked as generator
from record_trustmark import provenance
from tmid.codec import EncodingPlan, Identifier, PayloadError, Scheme, plan, unpack
from tmid.model_p import ModelP
from tmid.operations import _classify

if TYPE_CHECKING:
    from torch import Tensor
    from trustmark.datalayer import DataLayer

generator.SEED = d.FIRST


def validated_plan(s: d.Sample) -> EncodingPlan:
    entry = plan(s.value, case_sensitive=True)
    d.check(
        (entry.scheme.name, entry.identifier.kind.name, str(entry.identifier.value))
        == (s.scheme, s.kind, s.value),
        s.seed,
    )
    return entry


def metadata(kind: str, scheme: str) -> dict[str, Any]:
    record = provenance()
    d.check(record["commit_id"] == d.PIN, "Adobe Git revision")
    origin = json.loads((d.CONTROL / "observations/environment.json").read_bytes())
    models = Path(str(distribution("trustmark").locate_file("trustmark/models")))
    for name, h in origin["model_files"].items():
        d.check(d.sha((models / name).read_bytes()) == h, name)
    for name, h in origin["inputs"].items():
        d.check(d.sha((d.ROOT / name).read_bytes()) == h, name)
    files = [
        Path(__file__),
        Path(d.__file__),
        *sorted((d.ROOT / "tmid/src/tmid").glob("*.py")),
    ]
    return dict(
        kind=kind,
        scheme=scheme,
        model="P",
        strength=1.5,
        ecc=True,
        binary=True,
        python=platform.python_version(),
        device="cpu",
        threads=1,
        adobe=record,
        inputs=origin["inputs"],
        models=origin["model_files"],
        controls=d.CONTROL_SHA,
        code={
            str(p.resolve().relative_to(d.ROOT)): d.sha(p.read_bytes()) for p in files
        },
        packages={name: version(name) for name in origin["packages"]},
        formats=d.FORMATS,
    )


def encode(image: Image.Image, fmt: str) -> bytes:
    with io.BytesIO() as stream:
        if fmt == "png":
            image.save(stream, "PNG", compress_level=1)
        else:
            image.save(stream, "JPEG", quality=int(fmt.split("-")[1]), subsampling=2)
        return stream.getvalue()


@cache
def model_for(scheme: str) -> ModelP:
    import torch

    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.manual_seed(37)
    model = ModelP(scheme=Scheme[scheme])
    d.check(model._model.decoder.device.type == "cpu", "CPU required")
    return model


@cache
def layer(mode: int) -> DataLayer:
    from trustmark.datalayer import DataLayer

    if mode == -1:
        return DataLayer(100, verbose=False)
    return DataLayer(100, verbose=False, encoding_mode=mode)


def packet(bits: str, scheme: str) -> str:
    mode = d.SCHEMES.index(scheme)
    encoded = layer(mode).encode_binary([bits])[0]
    word = "".join(str(int(x)) for x in encoded)
    d.check(
        len(word) == 100 and word.startswith(bits) and word[96:] == f"{mode:04b}",
        scheme,
    )
    return word


def distance(a: str, b: str) -> int:
    return (int(a, 2) ^ int(b, 2)).bit_count()


def verify(row: d.Row, entry: EncodingPlan, reference: str) -> None:
    """Rebuild the truth and replay BCH independently of the live decoder."""
    key = row["seed"], row["format"]
    raw = row["raw_bits"]
    d.check(
        len(raw) == 100 and set(raw) <= {"0", "1"} and row["expected_100"] == reference,
        key,
    )
    d.check(
        all(math.isfinite(float(row[k])) and float(row[k]) >= 0 for k in d.SCORES), key
    )
    d.check(
        row["upper_bits"] == raw[96:98]
        and int(row["selector_errors"]) == distance(raw[98:], reference[98:])
        and int(row["errors_96"]) == distance(raw[:96], reference[:96]),
        key,
    )
    decoder = layer(-1)
    data = list(map(int, raw))
    payload, found, v = decoder.decode_bitstream(
        np.array([data], dtype=np.int32), MODE="binary"
    )[0]
    if not found:
        d.check(
            row["status"] == "not-detected"
            and not any(
                row[k]
                for k in (
                    "observed_scheme",
                    "observed_payload",
                    "observed_kind",
                    "observed_id_json",
                    "rejection",
                    *d.BCH,
                )
            ),
            key,
        )
        return
    cap, _, _, engine, mode = decoder.raw_payload_split(data)
    scheme = d.SCHEMES[v]
    d.check(
        v == mode == int(raw[98:], 2)
        and cap == d.CAP[scheme] == int(row["correction_capacity"]),
        key,
    )
    d.check(
        row["observed_scheme"] == scheme and row["observed_payload"] == payload, key
    )
    rebuilt = (
        reference
        if scheme == entry.scheme.name and payload == entry.bits
        else packet(payload, scheme)
    )
    used = len(engine.ECCstate.errloc)
    d.check(
        used
        == int(row["corrected_bits"])
        == int(row["reencoding_distance"])
        == distance(raw[:96], rebuilt[:96])
        <= cap
        and float(row["ecc_utilization"]) == used / cap,
        key,
    )
    try:
        result = unpack(payload, Scheme[scheme])
    except PayloadError as exc:
        d.check(
            row["status"] == "incompatible"
            and row["rejection"] == str(exc)
            and not row["observed_kind"]
            and not row["observed_id_json"],
            key,
        )
        return
    match = result == entry.identifier
    d.check(
        match == (reference == rebuilt)
        and not row["rejection"]
        and row["observed_kind"] == result.kind.name
        and row["observed_id_json"] == json.dumps(str(result.value))
        and row["status"] == ("correct" if match else "wrong-id"),
        key,
    )


def measure(
    s: d.Sample, entry: EncodingPlan, ref: str, formats: tuple[str, ...]
) -> list[d.Row]:
    model = model_for(s.scheme)
    rows = []
    captures = []

    def capture(module: object, inputs: object, output: Tensor) -> None:
        captures.append(
            "".join("1" if z > 0 else "0" for z in output.detach().cpu().tolist()[0])
        )

    with generator.make_source(s.seed - d.FIRST) as image:
        d.check(d.sha(encode(image, "png")) == s.digest, s.seed)
        marked = model.encode(image, entry.bits, strength=1.5)
    with marked, model._model.decoder.decoder.register_forward_hook(capture):
        for fmt in formats:
            data = encode(marked, fmt)
            with io.BytesIO(data) as buf, Image.open(buf) as opened:
                det, stats = model.decode_with_stats(opened)
            d.check(len(captures) == 1, s.seed)
            bits = captures.pop()
            result = _classify(det)
            kind = value = reason = ""
            if isinstance(result, Identifier):
                status = "correct" if result == entry.identifier else "wrong-id"
                kind = result.kind.name
                value = json.dumps(str(result.value))
            else:
                status = result.value
                if det.detected:
                    d.check(det.scheme is not None, s.seed)
                    try:
                        unpack(det.bits, Scheme[d.SCHEMES[int(bits[-2:], 2)]])
                    except PayloadError as exc:
                        reason = str(exc)
            values = (
                s.seed,
                s.family,
                fmt,
                s.kind,
                s.scheme,
                json.dumps(s.value),
                ref,
                d.sha(data),
                bits,
                sum(x != y for x, y in zip(bits[:96], ref[:96], strict=True)),
                bits[96:98],
                sum(x != y for x, y in zip(bits[-2:], ref[-2:], strict=True)),
                status,
                det.scheme.name if det.detected and det.scheme else "",
                det.bits if det.detected else "",
                kind,
                value,
                reason,
                *(getattr(stats, k) for k in (*d.BCH, *d.SCORES)),
            )
            row = {
                k: "" if v is None else str(v)
                for k, v in zip(d.HEADER, values, strict=True)
            }
            verify(row, entry, ref)
            rows.append(row)
    return rows


def scan(sample: d.Sample) -> list[d.Row]:
    entry = validated_plan(sample)
    ref = packet(entry.bits, sample.scheme)
    rows = measure(sample, entry, ref, d.FORMATS)
    wrong = [r for r in rows if r["status"] == "wrong-id"]
    if wrong:
        d.check(
            wrong == measure(sample, entry, ref, tuple(r["format"] for r in wrong)),
            sample.seed,
        )
    return rows


def save_block(block: Path, rows: list[d.Row]) -> None:
    with io.StringIO(newline="") as buf:
        out = csv.DictWriter(buf, fieldnames=d.HEADER, lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
        d.atomic(
            block,
            gzip.compress(buf.getvalue().encode("ascii"), compresslevel=5, mtime=0),
        )


def run(args: argparse.Namespace) -> None:
    start = time.monotonic()
    kind, scheme = args.kind, args.scheme
    d.check(scheme in d.cells(kind), (kind, scheme))
    folder = args.output / kind / scheme
    info = folder / "environment.json"
    env = metadata(kind, scheme)
    if not info.exists():
        d.check(
            not args.verify and (not folder.exists() or not any(folder.iterdir())),
            folder,
        )
        folder.mkdir(parents=True, exist_ok=True)
        d.save_json(info, env)
    d.check(json.loads(info.read_bytes()) == json.loads(json.dumps(env)), info)
    inputs = d.sha(info.read_bytes())
    totals: Counter[str] = Counter()
    hashes = set()
    with ProcessPoolExecutor(
        max_workers=args.workers, mp_context=mp.get_context("spawn")
    ) as pool:
        for i, items in d.groups(kind, scheme):
            block, marker = d.files(folder, i)
            saved = d.committed(block, marker, inputs, len(items) * 8)
            if not saved:
                d.check(not args.verify, marker)
                rows = []
                for j, batch in enumerate(pool.map(scan, items, chunksize=4), 1):
                    rows.extend(batch)
                    if j % 128 == 0:
                        print(
                            "measured",
                            i,
                            j,
                            round(time.monotonic() - start, 1),
                            flush=True,
                        )
                save_block(block, rows)
            samples = {s.seed: s for s in items}
            tally: Counter[str] = Counter()
            for row in d.read_block(block, items):
                digest = row["file_sha256"]
                d.check(len(digest) == 64 and digest not in hashes, digest)
                hashes.add(digest)
                if saved:
                    sample = samples[int(row["seed"])]
                    entry = validated_plan(sample)
                    verify(row, entry, packet(entry.bits, scheme))
                tally[row["status"]] += 1
            if not saved:
                d.save_json(
                    marker,
                    dict(
                        inputs=inputs,
                        sha256=d.sha(block.read_bytes()),
                        rows=sum(tally.values()),
                        outcomes=tally,
                        wrong_reproduced=tally["wrong-id"],
                    ),
                )
            record = json.loads(marker.read_bytes())
            d.check(
                record["outcomes"] == tally
                and record["wrong_reproduced"] == tally["wrong-id"],
                marker,
            )
            totals.update(tally)
            print(
                kind,
                scheme,
                i,
                dict(totals),
                round(time.monotonic() - start, 1),
                flush=True,
            )
            if args.stop_after == i:
                break


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("kind", choices=d.KINDS)
    parser.add_argument("scheme", choices=d.SCHEMES)
    parser.add_argument("--workers", type=int, choices=range(1, 9), default=8)
    parser.add_argument("--stop-after", type=int, choices=range(1, 11), default=10)
    parser.add_argument("--verify", action="store_true")
    for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[key] = "1"
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    run(parser.parse_args())


if __name__ == "__main__":
    main()
