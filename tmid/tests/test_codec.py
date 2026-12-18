"""Independent vectors for the protected payload."""

import pytest

from tmid.codec import Identifier, IdentifierError, Kind, Scheme, plan


@pytest.mark.parametrize(
    "raw,kind,value,scheme,hexadecimal",
    [
        ("0", Kind.UInt36, 0, Scheme.BCH_SUPER, "1000000000"),
        ("  ' 42 '  ", Kind.UInt36, 42, Scheme.BCH_SUPER, "100000002A"),
        ("68719476735", Kind.UInt36, 68719476735, Scheme.BCH_SUPER, "1FFFFFFFFF"),
        ('"68719476736"', Kind.UInt64, 68719476736, Scheme.BCH_4, "20000001000000000"),
        (
            "18446744073709551615",
            Kind.UInt64,
            18446744073709551615,
            Scheme.BCH_4,
            "2FFFFFFFFFFFFFFFF",
        ),
    ],
)
def test_integers(
    raw: str, kind: Kind, value: int, scheme: Scheme, hexadecimal: str
) -> None:
    p = plan(raw)
    assert p.identifier == Identifier(kind, value)
    assert p.scheme is scheme
    assert p.required_bits == len(hexadecimal) * 4 == scheme.capacity
    assert p.bits == "".join(f"{int(c, 16):04b}" for c in hexadecimal)


@pytest.mark.parametrize(
    "raw", ["18446744073709551616", "9" * 5000, "", ' " " ', "caf\u00e9", "１２"]
)
def test_invalid_identifiers(raw: str) -> None:
    with pytest.raises(IdentifierError):
        plan(raw)


def test_leading_zeros_are_not_integer_input() -> None:
    with pytest.raises(IdentifierError):
        plan("007")


def test_independent_integer_frames() -> None:
    import json
    from pathlib import Path

    from tmid.codec import unpack

    for hx, scheme, kind, value in json.loads(
        (Path(__file__).parent / "fixtures" / "integers.json").read_text()
    ):
        assert unpack(
            bin(int(hx, 16))[2:].zfill(len(hx) * 4), Scheme[scheme]
        ) == Identifier(Kind[kind], value)


@pytest.mark.parametrize(
    "bits,scheme",
    [
        ("0001" + "0" * 57, Scheme.BCH_5),
        ("0010" + "0" * 36, Scheme.BCH_SUPER),
        ("0001" + "0" * 35, Scheme.BCH_SUPER),
        ("0001" + "0" * 35 + "x", Scheme.BCH_SUPER),
        *[
            (f"{v:04b}" + "0" * 36, Scheme.BCH_SUPER)
            for v in (0, 3, 4, 8, 9, 10, 11, 12, 13, 14, 15)
        ],
    ],
)
def test_bad_frames(bits: str, scheme: Scheme) -> None:
    from tmid.codec import PayloadError, unpack

    with pytest.raises(PayloadError):
        unpack(bits, scheme)
