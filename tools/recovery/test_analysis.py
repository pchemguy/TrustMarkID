"""Exercise the counting policy without running inference."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analysis


@pytest.mark.parametrize(
    "bits,used,failed",
    [
        ("00", "2", set()),
        ("00", "3", {"full", "either"}),
        ("10", "2", {"upper", "either"}),
        ("01", "3", {"upper", "full", "either"}),
    ],
)
def test_policy_matrix(bits: str, used: str, failed: set[str]) -> None:
    row = {"upper_bits": bits, "corrected_bits": used, "correction_capacity": "3"}
    assert set(analysis.rejections(row)) == failed


def test_rates_and_escapes() -> None:
    assert analysis.rate(7, 0) == "-"
    assert analysis.rate(1, 4) == "25.00%"
    assert "|" not in analysis.code("a|b")
    assert "<script>" not in analysis.code("<script>")
