"""Deterministic inputs and checkpoint handling for the paired recovery study."""

import csv
import gzip
import hashlib
import io
import json
import os
import random
import string
import tempfile
from collections.abc import Iterator
from functools import cache
from pathlib import Path
from typing import Any, NamedTuple

ROOT = Path(__file__).resolve().parents[2]
CONTROL = (
    ROOT
    / "docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series"
)
CONTROL_SHA = "e39c553d9ed2ea42c88788c98ef835797daa7054afb1958f004c98b39261ccb8"
PIN = "4c60b9fdb4125fca3001f0803e6890a6b55371ac"
FIRST = 25_000_000
N = 10_240
KINDS = ("UInt36", "UInt64", "ASCII5", "ASCII6", "ASCII7")
SCHEMES = ("BCH_SUPER", "BCH_5", "BCH_4", "BCH_3")
CAP = dict(zip(SCHEMES, (8, 5, 4, 3), strict=True))
FAMILIES = ("rings", "shapes", "text", "texture")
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
LENGTHS = {"ASCII5": (7, 11, 12, 14), "ASCII6": (6, 9, 10, 11), "ASCII7": (5, 8, 9, 10)}
SCORES = ("mean_abs_logit", "p10_abs_logit", "schema_min_abs_logit")
BCH = (
    "corrected_bits",
    "correction_capacity",
    "ecc_utilization",
    "reencoding_distance",
)
HEADER = (
    "seed",
    "family",
    "format",
    "expected_kind",
    "expected_scheme",
    "expected_id_json",
    "expected_100",
    "file_sha256",
    "raw_bits",
    "errors_96",
    "upper_bits",
    "selector_errors",
    "status",
    "observed_scheme",
    "observed_payload",
    "observed_kind",
    "observed_id_json",
    "rejection",
    *BCH,
    *SCORES,
)
Row = dict[str, str]


class Sample(NamedTuple):
    seed: int
    family: str
    digest: str
    kind: str
    scheme: str
    value: str


def check(ok: bool, message: object) -> None:
    if not ok:
        raise ValueError(message)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def cells(kind: str) -> tuple[str, ...]:
    check(kind in KINDS, kind)
    return {"UInt36": ("BCH_SUPER",), "UInt64": ("BCH_4",)}.get(kind, SCHEMES)


@cache
def controls() -> tuple[tuple[int, str, str, str], ...]:
    raw = (CONTROL / "observations/png.csv").read_bytes()
    check(sha(raw) == CONTROL_SHA, "unexpected control data")
    rows = list(csv.DictReader(io.StringIO(raw.decode("ascii"))))
    check(len(rows) == N, "control count")
    mapping = {}
    for family in FAMILIES:
        seeds = sorted(
            (int(r["seed"]) for r in rows if r["family"] == family),
            key=lambda s: (sha(f"recovery:{s}".encode()), s),
        )
        check(len(seeds) == 2560, family)
        for i, seed in enumerate(seeds):
            mapping[seed] = SCHEMES[i // 640]
    result = []
    for i, r in enumerate(rows):
        seed = int(r["seed"])
        check(seed == FIRST + i and r["family"] == FAMILIES[i % 4], seed)
        result.append((seed, r["family"], r["file_sha256"], mapping[seed]))
    return tuple(result)


def draw(rng: random.Random, kind: str, scheme: str) -> str:
    if kind == "UInt36":
        return str(rng.randrange(1 << 36))
    if kind == "UInt64":
        return str(rng.randrange(1 << 36, 1 << 64))
    length = LENGTHS[kind][SCHEMES.index(scheme)]
    if kind == "ASCII5":
        return "".join(rng.choices(string.ascii_uppercase, k=length))
    if kind == "ASCII6":
        return rng.choice(string.digits) + "".join(
            rng.choices(string.ascii_uppercase, k=length - 1)
        )
    return "x" + "".join(
        rng.choices(string.ascii_letters + string.digits, k=length - 1)
    )


@cache
def schedule(kind: str) -> tuple[Sample, ...]:
    allowed = cells(kind)
    used = set()
    result = []
    for seed, family, digest, assigned in controls():
        scheme = allowed[0] if len(allowed) == 1 else assigned
        rng = random.Random(f"recovery:{kind}:{seed}")
        value = draw(rng, kind, scheme)
        while value in used:
            value = draw(rng, kind, scheme)
        used.add(value)
        result.append(Sample(seed, family, digest, kind, scheme, value))
    return tuple(result)


def groups(kind: str, scheme: str) -> Iterator[tuple[int, tuple[Sample, ...]]]:
    check(scheme in cells(kind), (kind, scheme))
    items = tuple(s for s in schedule(kind) if s.scheme == scheme)
    n = 1024 if kind.startswith("UInt") else 256
    check(len(items) == 10 * n, scheme)
    for i in range(10):
        yield i + 1, items[i * n : (i + 1) * n]


def atomic(path: Path, raw: bytes) -> None:
    with tempfile.NamedTemporaryFile(
        dir=path.parent, delete=False, prefix=".partial-"
    ) as out:
        tmp = Path(out.name)
        out.write(raw)
        out.flush()
        os.fsync(out.fileno())
    os.replace(tmp, path)


def save_json(path: Path, data: object) -> None:
    atomic(path, (json.dumps(data, indent=2, sort_keys=True) + "\n").encode("ascii"))


def committed(block: Path, marker: Path, inputs: str, n: int) -> bool:
    if not marker.exists():
        return False
    rec = json.loads(marker.read_bytes())
    check(
        rec["inputs"] == inputs
        and rec["rows"] == n
        and rec["sha256"] == sha(block.read_bytes()),
        marker,
    )
    return True


def files(folder: Path, i: int) -> tuple[Path, Path]:
    return folder / f"block-{i:02}.csv.gz", folder / f"block-{i:02}.json"


def read_block(path: Path, items: tuple[Sample, ...]) -> Iterator[Row]:
    with gzip.open(path, "rt", encoding="ascii", newline="") as stream:
        reader = csv.DictReader(stream)
        check(tuple(reader.fieldnames or ()) == HEADER, path)
        for s in items:
            for fmt in FORMATS:
                r = next(reader, None)
                if r is None:
                    raise ValueError(f"missing {s.seed}/{fmt}")
                check(
                    (
                        r["seed"],
                        r["family"],
                        r["format"],
                        r["expected_kind"],
                        r["expected_scheme"],
                        r["expected_id_json"],
                    )
                    == (
                        str(s.seed),
                        s.family,
                        fmt,
                        s.kind,
                        s.scheme,
                        json.dumps(s.value),
                    ),
                    (s.seed, fmt),
                )
                yield r
        check(next(reader, None) is None, path)
