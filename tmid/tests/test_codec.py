"""Independent vectors for the protected payload."""

import pytest

from tmid.codec import Identifier, IdentifierError, Kind, Scheme, plan


@pytest.mark.parametrize(
    "raw,kind,value,scheme,hexadecimal",
    [
        ("0", Kind.UInt36, 0, Scheme.BCH_SUPER, "1000000000"),
        ("  ' 42 '  ", Kind.UInt36, 42, Scheme.BCH_SUPER, "100000002A"),
        ("68719476735", Kind.UInt36, 68719476735, Scheme.BCH_SUPER, "1FFFFFFFFF"),
        ('"68719476736"', Kind.UInt64, 68719476736, Scheme.BCH_4, "A0000001000000000"),
        (
            "18446744073709551615",
            Kind.UInt64,
            18446744073709551615,
            Scheme.BCH_4,
            "AFFFFFFFFFFFFFFFF",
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
    assert plan("007").identifier == Identifier(Kind.ASCII6, "007")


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
        ("1001" + "0" * 57, Scheme.BCH_5),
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


# Expected high bits from the Adobe selectors 00, 01, 10 and 11.
PARITY = {
    Scheme.BCH_SUPER: "0",
    Scheme.BCH_5: "1",
    Scheme.BCH_4: "1",
    Scheme.BCH_3: "0",
}


@pytest.mark.parametrize("scheme", list(Scheme))
@pytest.mark.parametrize(
    "code,body,kind,value",
    [
        ("001", f"{42:036b}", Kind.UInt36, 42),
        ("010", f"{1 << 36:064b}", Kind.UInt64, 1 << 36),
        ("101", "00001000001", Kind.ASCII5, "A@"),
        ("110", "010000010000010111", Kind.ASCII6, "007"),
        ("111", "100000100000001", Kind.ASCII7, "A\x00"),
    ],
)
def test_scheme_parity(
    scheme: Scheme, code: str, body: str, kind: Kind, value: int | str
) -> None:
    from tmid.codec import PayloadError, unpack

    parity = PARITY[scheme]
    if kind in (Kind.UInt36, Kind.UInt64) and len(body) + 4 != scheme.capacity:
        # A valid parity bit cannot legitimize an integer of the wrong width.
        with pytest.raises(PayloadError, match="integer width"):
            unpack((parity + code).ljust(scheme.capacity, "0"), scheme)
        return

    bits = (parity + code + body).ljust(scheme.capacity, "0")
    assert unpack(bits, scheme) == Identifier(kind, value)
    opposite = "1" if parity == "0" else "0"
    with pytest.raises(PayloadError, match="parity"):
        unpack(opposite + bits[1:], scheme)


@pytest.mark.parametrize("scheme", list(Scheme))
@pytest.mark.parametrize("code", ["000", "011", "100"])
def test_reserved_type_with_correct_parity(scheme: Scheme, code: str) -> None:
    from tmid.codec import PayloadError, unpack

    with pytest.raises(PayloadError, match="unassigned type"):
        unpack((PARITY[scheme] + code).ljust(scheme.capacity, "0"), scheme)


def fixed_frame(hx: str) -> str:
    return f"{int(hx, 16):040b}"


@pytest.mark.parametrize(
    "hx,kind,value",
    [("5082000000", Kind.ASCII5, "A@"), ("7820200000", Kind.ASCII7, "A\x00")],
)
def test_terminated_frames(hx: str, kind: Kind, value: str) -> None:
    from tmid.codec import unpack

    for scheme in Scheme:
        assert unpack(
            (PARITY[scheme] + fixed_frame(hx)[1:]).ljust(scheme.capacity, "0"), scheme
        ) == Identifier(kind, value)


@pytest.mark.parametrize("prefix", ["0101", "0111"])
@pytest.mark.parametrize("field", ["", "1", "01", "1111", "00000000001" + "1"])
def test_invalid_end_bit(prefix: str, field: str) -> None:
    from tmid.codec import PayloadError, unpack

    with pytest.raises(PayloadError):
        unpack((prefix + field).ljust(40, "0"), Scheme.BCH_SUPER)


def test_read_keeps_stored_case() -> None:
    from tmid.codec import unpack

    bits = "0111" + "1100001" + "1" + "0" * 28
    assert unpack(bits, Scheme.BCH_SUPER) == Identifier(Kind.ASCII7, "a")


@pytest.mark.parametrize(
    "bits,value",
    [
        (fixed_frame("64105C0000"), "007"),
        (fixed_frame("E4105C0000") + "0" * 21, "007"),
        (fixed_frame("6863B65348"), "ACME-("),
        ("0110" + "100001" + "000000" + "100010" + "0" * 18, "A B"),
        ("0110" + "010111" + "0" * 30, "7"),
    ],
)
def test_ascii6_groups(bits: str, value: str) -> None:
    from tmid.codec import unpack

    assert unpack(bits, Scheme(len(bits))) == Identifier(Kind.ASCII6, value)


@pytest.mark.parametrize("scheme", list(Scheme))
def test_ascii6_bad_padding(scheme: Scheme) -> None:
    from tmid.codec import PayloadError, unpack

    with pytest.raises(PayloadError):
        unpack((PARITY[scheme] + "110").ljust(scheme.capacity, "0"), scheme)
    good = (PARITY[scheme] + fixed_frame("64105C0000")[1:]).ljust(scheme.capacity, "0")
    for i in range((scheme.capacity - 4) % 6):
        with pytest.raises(PayloadError):
            unpack(good[: -(i + 1)] + "1" + "0" * i, scheme)


@pytest.mark.parametrize(
    "raw,options,kind,value",
    [
        ('   " acme-co "   ', {}, Kind.ASCII5, "ACME_CO"),
        ("a-b 7", {}, Kind.ASCII6, "A-B 7"),
        ("'a-b c'", {"keep_dashes": True}, Kind.ASCII6, "A-B C"),
        ("a-b c", {"keep_spaces": True}, Kind.ASCII6, "A-B C"),
        ("a-b c", {"case_sensitive": True}, Kind.ASCII7, "a-b c"),
        (
            " a-b c ",
            {"case_sensitive": True, "keep_dashes": True, "keep_spaces": True},
            Kind.ASCII7,
            "a-b c",
        ),
        (" A-B C ", {"keep_spaces": True, "keep_dashes": True}, Kind.ASCII6, "A-B C"),
        ("a-B", {"keep_spaces": True}, Kind.ASCII5, "A_B"),
        ("'\"7\"'", {}, Kind.ASCII6, '"7"'),
        (" +1 ", {}, Kind.ASCII6, "+1"),
        ("-7", {}, Kind.ASCII6, "-7"),
        ("007", {}, Kind.ASCII6, "007"),
        ("a\tb", {}, Kind.ASCII7, "A\tB"),
        ("\u200342 ", {}, Kind.UInt36, 42),
    ],
)
def test_selection(
    raw: str, options: dict[str, bool], kind: Kind, value: str | int
) -> None:
    assert plan(raw, **options).identifier == Identifier(kind, value)


@pytest.mark.parametrize(
    "value,count,hx",
    [
        ("A@", 15, "5082000000"),
        ("007", 22, "64105C0000"),
        ("ACME-(", 40, "6863B65348"),
        ("A\x00", 19, "7820200000"),
    ],
)
def test_fixed_writes(value: str, count: int, hx: str) -> None:
    p = plan(value)
    assert p.required_bits == count
    assert p.bits == fixed_frame(hx)


@pytest.mark.parametrize("index", range(4))
@pytest.mark.parametrize(
    "char,code,group,end,maxima",
    [
        ("@", "101", "00000", "1", (7, 11, 12, 14)),
        ("!", "110", "000001", "", (6, 9, 10, 11)),
        ("~", "111", "1111110", "1", (5, 8, 9, 10)),
    ],
)
def test_character_limits(
    index: int, char: str, code: str, group: str, end: str, maxima: tuple[int, ...]
) -> None:
    from tmid.codec import unpack

    for n in (maxima[index], maxima[index] + 1):
        raw = char * n
        body = code + group * n + end
        if len(body) + 1 > 75:
            with pytest.raises(IdentifierError, match=f"{len(body) + 1}.*75"):
                plan(raw)
            continue
        expected = list(Scheme)[index + (n > maxima[index])]
        required = PARITY[expected] + body
        p = plan(raw)
        assert p.scheme is expected
        assert p.required_bits == len(required)
        assert p.bits == required.ljust(expected.capacity, "0")
        assert unpack(p.bits, p.scheme) == Identifier(Kind(code), raw)
