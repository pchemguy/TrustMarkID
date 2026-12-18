"""Independent vectors for the protected payload."""

import pytest

from tmid.codec import Identifier, IdentifierError, Kind, Scheme, plan


@pytest.mark.parametrize(
    "raw,kind,value,scheme,hexadecimal",
    [
        ("0", Kind.UInt36, 0, Scheme.BCH_SUPER, "1000000000"),
        ("  ' 42 '  ", Kind.UInt36, 42, Scheme.BCH_SUPER, "100000002A"),
        ("68719476735", Kind.UInt36, 68719476735, Scheme.BCH_SUPER, "1FFFFFFFFF"),
        ('"68719476736"', Kind.UInt64, 68719476736, Scheme.BCH_4, "90000001000000000"),
        (
            "18446744073709551615",
            Kind.UInt64,
            18446744073709551615,
            Scheme.BCH_4,
            "9FFFFFFFFFFFFFFFF",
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
        ("0101" + "0" * 57, Scheme.BCH_5),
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


# Independent expected selector strings, in transmitted order.
SELECTORS = {
    Scheme.BCH_SUPER: "00",
    Scheme.BCH_5: "01",
    Scheme.BCH_4: "10",
    Scheme.BCH_3: "11",
}


@pytest.mark.parametrize("scheme", list(Scheme))
@pytest.mark.parametrize(
    "code,body,kind,value",
    [
        ("00", "00001000001", Kind.ASCII5, "A@"),
        ("10", "010000010000010111", Kind.ASCII6, "007"),
        ("11", "100000100000001", Kind.ASCII7, "A\x00"),
    ],
)
def test_text_under_each_scheme(
    scheme: Scheme, code: str, body: str, kind: Kind, value: str
) -> None:
    from tmid.codec import unpack

    bits = (SELECTORS[scheme] + code + body).ljust(scheme.capacity, "0")
    assert unpack(bits, scheme) == Identifier(kind, value)


@pytest.mark.parametrize("scheme,selector", list(SELECTORS.items()))
@pytest.mark.parametrize("prefix", [f"{n:04b}" for n in range(16)])
def test_prefix_matrix(scheme: Scheme, selector: str, prefix: str) -> None:
    """Exercise each of the 16 protected prefixes at all four detected widths."""
    from tmid.codec import PayloadError, unpack

    code = prefix[2:]
    # A small integer checks that width comes only from the detected scheme.
    fields = {
        "00": "000001",  # @ and its end bit
        "01": f"{7:0{scheme.capacity - 4}b}",
        "10": "010111",  # 7
        "11": "00000001",  # NUL and its end bit
    }
    bits = (prefix + fields[code]).ljust(scheme.capacity, "0")
    if prefix[:2] != selector:
        with pytest.raises(PayloadError, match="selector mismatch"):
            unpack(bits, scheme)
    elif prefix in ("0101", "1101"):
        with pytest.raises(PayloadError, match="integer width"):
            unpack(bits, scheme)
    else:
        expected = {
            "00": Identifier(Kind.ASCII5, "@"),
            "01": Identifier(Kind.UInt36 if selector == "00" else Kind.UInt64, 7),
            "10": Identifier(Kind.ASCII6, "7"),
            "11": Identifier(Kind.ASCII7, "\x00"),
        }
        assert unpack(bits, scheme) == expected[code]


def test_integer_kinds_have_distinct_identity() -> None:
    from tmid.codec import unpack

    narrow = unpack("0001" + "0" * 36, Scheme.BCH_SUPER)
    wide = unpack("1001" + "0" * 64, Scheme.BCH_4)
    assert narrow != wide
    assert narrow.kind is Kind.UInt36 and wide.kind is Kind.UInt64
    assert narrow.value == wide.value == 0


def fixed_frame(hx: str) -> str:
    return f"{int(hx, 16):040b}"


@pytest.mark.parametrize(
    "hx,kind,value",
    [("0082000000", Kind.ASCII5, "A@"), ("3820200000", Kind.ASCII7, "A\x00")],
)
def test_terminated_frames(hx: str, kind: Kind, value: str) -> None:
    from tmid.codec import unpack

    for scheme in Scheme:
        assert unpack(
            (SELECTORS[scheme] + fixed_frame(hx)[2:]).ljust(scheme.capacity, "0"),
            scheme,
        ) == Identifier(kind, value)


@pytest.mark.parametrize("prefix", ["0000", "0011"])
@pytest.mark.parametrize("field", ["", "1", "01", "1111", "00000000001" + "1"])
def test_invalid_end_bit(prefix: str, field: str) -> None:
    from tmid.codec import PayloadError, unpack

    with pytest.raises(PayloadError):
        unpack((prefix + field).ljust(40, "0"), Scheme.BCH_SUPER)


def test_read_keeps_stored_case() -> None:
    from tmid.codec import unpack

    bits = "0011" + "1100001" + "1" + "0" * 28
    assert unpack(bits, Scheme.BCH_SUPER) == Identifier(Kind.ASCII7, "a")


@pytest.mark.parametrize(
    "bits,value",
    [
        (fixed_frame("24105C0000"), "007"),
        (fixed_frame("64105C0000") + "0" * 21, "007"),
        (fixed_frame("2863B65348"), "ACME-("),
        ("0010" + "100001" + "000000" + "100010" + "0" * 18, "A B"),
        ("0010" + "010111" + "0" * 30, "7"),
    ],
)
def test_ascii6_groups(bits: str, value: str) -> None:
    from tmid.codec import unpack

    assert unpack(bits, Scheme(len(bits))) == Identifier(Kind.ASCII6, value)


@pytest.mark.parametrize("scheme", list(Scheme))
def test_ascii6_bad_padding(scheme: Scheme) -> None:
    from tmid.codec import PayloadError, unpack

    with pytest.raises(PayloadError):
        unpack((SELECTORS[scheme] + "10").ljust(scheme.capacity, "0"), scheme)
    good = (SELECTORS[scheme] + fixed_frame("24105C0000")[2:]).ljust(
        scheme.capacity, "0"
    )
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
        ("A@", 15, "0082000000"),
        ("007", 22, "24105C0000"),
        ("ACME-(", 40, "2863B65348"),
        ("A\x00", 19, "3820200000"),
    ],
)
def test_fixed_writes(value: str, count: int, hx: str) -> None:
    p = plan(value)
    assert p.required_bits == count
    assert p.bits == fixed_frame(hx)


@pytest.mark.parametrize("index", range(4))
@pytest.mark.parametrize(
    "char,kind,code,group,end,maxima",
    [
        ("@", Kind.ASCII5, "00", "00000", "1", (7, 11, 12, 14)),
        ("!", Kind.ASCII6, "10", "000001", "", (6, 9, 10, 11)),
        ("~", Kind.ASCII7, "11", "1111110", "1", (5, 8, 9, 10)),
    ],
)
def test_character_limits(
    index: int,
    char: str,
    kind: Kind,
    code: str,
    group: str,
    end: str,
    maxima: tuple[int, ...],
) -> None:
    from tmid.codec import unpack

    for n in (maxima[index], maxima[index] + 1):
        raw = char * n
        body = code + group * n + end
        if len(body) + 2 > 75:
            with pytest.raises(IdentifierError, match=f"{len(body) + 2}.*75"):
                plan(raw)
            continue
        expected = list(Scheme)[index + (n > maxima[index])]
        required = SELECTORS[expected] + body
        p = plan(raw)
        assert p.scheme is expected
        assert p.required_bits == len(required)
        assert p.bits == required.ljust(expected.capacity, "0")
        assert unpack(p.bits, p.scheme) == Identifier(kind, raw)
