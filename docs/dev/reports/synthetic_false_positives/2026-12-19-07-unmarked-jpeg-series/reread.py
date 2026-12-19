"""Regenerate the Adobe detections, verify the model output and check every accepted ID via the CLI."""

from __future__ import annotations

import argparse
import contextlib
import csv
import io
import json
import tempfile
from collections import Counter
from collections.abc import Iterator
from pathlib import Path
from typing import TYPE_CHECKING

from PIL import Image
from scan import (
    FIELDS,
    QUALITIES,
    SEED,
    N,
    adobe,
    check,
    digest,
    encode,
    label,
    reader,
)

# Import the repository generator after scan adds tools/ to the search path.
# isort: split
import generate_unmarked as generator
from tmid.cli import main as cli
from tmid.operations import Identifier, _classify

if TYPE_CHECKING:
    from torch import Tensor

BCH = ("corrected_bits", "correction_capacity", "reencoding_distance")
SCORES = ("mean_abs_logit", "p10_abs_logit", "schema_min_abs_logit")
Row = dict[str, str]


def records(observations: Path) -> Iterator[tuple[int, Row]]:
    with contextlib.ExitStack() as stack:
        files = {
            q: stack.enter_context(
                (observations / f"{label(q)}.csv").open(encoding="ascii", newline="")
            )
            for q in QUALITIES
        }
        inputs = {q: csv.DictReader(f) for q, f in files.items()}
        for index in range(N):
            for q, rows in inputs.items():
                row = next(rows)
                check(
                    rows.fieldnames == list(FIELDS)
                    and int(row["seed"]) == SEED + index,
                    (index, q),
                )
                yield q, row
        check(
            all(next(rows, None) is None for rows in inputs.values()),
            "unexpected extra rows",
        )


def verify(inputs: Iterator[tuple[int, Row]], output: Path) -> None:
    adobe()
    generator.SEED = SEED
    model = reader()
    raw: list[str] = []
    totals: Counter[tuple[int, str]] = Counter()
    last = -1

    def capture(module: object, inputs: object, out: Tensor) -> None:
        raw.append("".join(str(int(x)) for x in (out[0] > 0).cpu().tolist()))

    with (
        tempfile.TemporaryDirectory() as tmp,
        model._model.decoder.decoder.register_forward_hook(capture),
    ):
        for pos, (q, row) in enumerate(inputs):
            last = pos
            index, j = divmod(pos, len(QUALITIES))
            seed = int(row["seed"])
            key = (seed, q)
            check(seed == SEED + index and q == QUALITIES[j], key)
            if row["status"] == "not-detected":
                continue
            with generator.make_source(index) as image:
                data = encode(image, q)
            check(digest(data) == row["file_sha256"], key)
            with io.BytesIO(data) as buf, Image.open(buf) as reopened:
                detection, stats = model.decode_with_stats(reopened)
            check(raw == [row["raw_bits"]], key)
            raw.clear()
            check(
                detection.detected
                and detection.scheme is not None
                and detection.scheme.name == row["scheme"],
                key,
            )
            check(all(getattr(stats, k) == float(row[k]) for k in BCH + SCORES), key)
            result = _classify(detection)
            check(isinstance(result, Identifier) == (row["status"] == "accepted"), key)
            if isinstance(result, Identifier):
                path = Path(tmp) / ("input.jpg" if q else "input.png")
                path.write_bytes(data)
                with contextlib.redirect_stdout(io.StringIO()) as stdout:
                    rc = cli(["read", "--stats", str(path)])
                record = json.loads(stdout.getvalue())
                check(
                    rc == 0
                    and record["status"] == "compatible"
                    and record["scheme"] == row["scheme"],
                    key,
                )
                check(
                    record["identifier"]
                    == str(result.value)
                    == json.loads(row["identifier_json"]),
                    key,
                )
                check(record["encoding"] == result.kind.name == row["kind"], key)
                check(
                    all(record["stats"][k] == float(row[k]) for k in BCH + SCORES), key
                )
                check(record["stats"]["ecc_utilization"] == stats.ecc_utilization, key)
            totals[q, row["status"]] += 1
    check(last + 1 == N * len(QUALITIES), "incomplete input")
    with output.open("x", encoding="ascii", newline="") as dst:
        writer = csv.writer(dst, lineterminator="\n")
        writer.writerow(
            (
                "format",
                "files",
                "detections_reproduced",
                "rejected_reproduced",
                "accepted_cli_verified",
            )
        )
        for q in QUALITIES:
            a, r = totals[q, "accepted"], totals[q, "rejected"]
            writer.writerow((label(q), N, a + r, r, a))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    parser.add_argument("output", type=Path, help="new verification CSV")
    args = parser.parse_args()
    verify(records(args.observations), args.output)


if __name__ == "__main__":
    main()
