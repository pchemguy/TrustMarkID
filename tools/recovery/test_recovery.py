"""Offline tests for the matched recovery study."""

import json
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import design as d
from run import validated_plan


@pytest.mark.parametrize("kind", ("UInt36", "UInt64", "ASCII5", "ASCII6", "ASCII7"))
def test_matching_and_plans(kind: str) -> None:
    samples = d.schedule(kind)
    assert len(samples) == len({s.value for s in samples}) == 10240
    assert [s.seed for s in samples] == list(range(25000000, 25010240))
    counts = Counter((s.family, s.scheme) for s in samples)
    assert set(counts.values()) == ({640} if kind.startswith("ASCII") else {2560})
    assert set(x.scheme for x in samples) == set(d.cells(kind))
    for sample in samples:
        entry = validated_plan(sample)
        assert str(entry.identifier.value) == sample.value
        assert entry.identifier.kind.name == kind
        assert entry.scheme.name == sample.scheme
    if kind.startswith("ASCII"):
        assert [(s.seed, s.scheme) for s in samples] == [
            (s.seed, s.scheme) for s in d.schedule("ASCII5")
        ]


def test_checkpoint(tmp_path: Path) -> None:
    folder = tmp_path / "cell"
    folder.mkdir()
    with pytest.raises(ValueError):
        d.check(False, "mismatch")
    marker = folder / "block.json"
    block = folder / "block.csv.gz"
    d.atomic(block, b"partial")
    assert not d.committed(block, marker, "inputs", 32)
    d.atomic(
        marker,
        json.dumps(
            dict(inputs="inputs", rows=32, sha256=d.sha(block.read_bytes()))
        ).encode(),
    )
    assert d.committed(block, marker, "inputs", 32)
    for rev, count in [("changed", 32), ("inputs", 16)]:
        with pytest.raises(ValueError):
            d.committed(block, marker, rev, count)
    block.write_bytes(b"changed")
    with pytest.raises(ValueError):
        d.committed(block, marker, "inputs", 32)
