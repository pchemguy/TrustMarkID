"""Regression checks for the standalone recovery comparison."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import combine as c


def test_pairs_keep_direction_and_exclude_unmatched_png() -> None:
    raw = {
        (0, "png"): ("correct", "correct", "wrong-id"),
        (0, "jpeg-30"): ("wrong-id", "correct", "wrong-id"),
        (1, "png"): ("correct", "correct", "correct"),
        (1, "jpeg-30"): ("correct", "not-detected", "wrong-id"),
    }
    rows = list(c.paired(raw, ["BCH_4", "BCH_4"]))

    def find(scope: str, other: str) -> c.Record:
        return next(
            r
            for r in rows
            if r["scope"] == scope
            and r["format"] == "jpeg-30"
            and r["scheme"] == "all"
            and r["left"] == "ASCII5"
            and r["right"] == other
        )

    a = find("all", "ASCII6")
    assert [
        a[x]
        for x in ("pairs", "left_only_correct", "right_only_correct", "left_only_wrong")
    ] == [2, 1, 1, 1]
    assert find("all", "ASCII7")["both_wrong"] == 1
    b = find("verified", "ASCII7")
    assert b["pairs"] == b["right_only_wrong"] == b["left_only_correct"] == 1


def test_missing_pair_is_an_error() -> None:
    with pytest.raises(ValueError):
        list(c.paired({(0, "png"): ("correct", "correct", "")}, ["BCH_5"]))


def test_rates_and_duplicate_source() -> None:
    assert c.fraction(0, 0) == ""
    assert c.fraction(0, 5) == "0.00000000"
    g = c.Group()
    for bit in (1, 1, 4):
        g.add(
            {
                "status": "wrong-id",
                "expected_kind": "ASCII5",
                "observed_kind": "ASCII5",
                "expected_scheme": "BCH_3",
                "observed_scheme": "BCH_3",
                "raw_bits": "0" * 96 + "0011",
                "observed_payload": "11",
                "selector_errors": "0",
                "upper_bits": "00",
                "corrected_bits": "2",
                "correction_capacity": "3",
                "errors_96": "8",
                "reencoding_distance": "2",
            },
            bit,
        )
    assert g.sources.bit_count() == 2
    row = g.policy("either")
    assert row["wrong_kept"] == 3 and row["wrong_sources_kept"] == 2
    assert row["correct_loss_rate"] == ""
    assert row["wrong_share_kept"] == "1.00000000"


def test_control_policies_do_not_count_rejected_detections() -> None:
    row = {
        "status": "rejected",
        "raw_bits": "0" * 100,
        "corrected_bits": "1",
        "correction_capacity": "4",
    }
    assert c.control_policies(row) == ()
    row["status"] = "accepted"
    assert c.control_policies(row) == ("none", "upper", "full", "either")
    row["raw_bits"] = "0" * 96 + "1000"
    assert c.control_policies(row) == ("none", "full")


def test_page_round_trip() -> None:
    import json

    import explorer

    data = {"sample": "</script><script>alert(1)</script>"}
    page = explorer.page(data).decode()
    block = page.split('id="data">', 1)[1].split("</script>", 1)[0]
    assert "<" not in block
    assert json.loads(block) == data
