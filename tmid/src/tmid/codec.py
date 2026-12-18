"""Encode identifiers for TrustMark's protected payload. No model or image imports."""

from dataclasses import dataclass
from enum import Enum


class IdentifierError(ValueError):
    """The supplied identifier cannot be represented."""


_UNSIGNED = "01"


class Kind(Enum):
    """A type code and field or character width uniquely identify a kind."""

    UInt36 = _UNSIGNED, 36
    UInt64 = _UNSIGNED, 64
    ASCII5 = "00", 5
    ASCII6 = "10", 6
    ASCII7 = "11", 7

    def __init__(self, code: str, width: int) -> None:
        self.code = code
        self.width = width


# ASCII value represented by an all-zero character group.
_OFFSETS = {Kind.ASCII5: 64, Kind.ASCII6: 32, Kind.ASCII7: 0}
_TEXT_BY_CODE = {kind.code: kind for kind in _OFFSETS}


class Scheme(Enum):
    """Iteration order is strongest to weakest error correction."""

    BCH_SUPER = 40
    BCH_5 = 61
    BCH_4 = 68
    BCH_3 = 75

    @property
    def capacity(self) -> int:
        return self.value


# The low two bits of Adobe's unprotected version field select the BCH scheme.
_SELECTORS = {
    Scheme.BCH_SUPER: "00",
    Scheme.BCH_5: "01",
    Scheme.BCH_4: "10",
    Scheme.BCH_3: "11",
}
_INTEGER_BY_SCHEME = {Scheme.BCH_SUPER: Kind.UInt36, Scheme.BCH_4: Kind.UInt64}


@dataclass(frozen=True, slots=True)
class Identifier:
    kind: Kind
    value: int | str


@dataclass(frozen=True, slots=True)
class EncodingPlan:
    identifier: Identifier
    required_bits: int
    scheme: Scheme
    bits: str


def _frame(identifier: Identifier, field: str) -> EncodingPlan:
    # Reserve the full sstt prefix before selecting the strongest scheme that fits.
    required = 4 + len(field)
    for scheme in Scheme:
        if required <= scheme.capacity:
            bits = _SELECTORS[scheme] + identifier.kind.code + field
            return EncodingPlan(
                identifier, required, scheme, bits.ljust(scheme.capacity, "0")
            )
    raise IdentifierError(
        f"identifier requires {required} bits, maximum {Scheme.BCH_3.capacity}"
    )


def _select(
    identifier: str,
    *,
    case_sensitive: bool = False,
    keep_spaces: bool = False,
    keep_dashes: bool = False,
) -> Identifier:
    """Return the stored value after normalization and type selection."""
    text = identifier.strip()
    if len(text) >= 2 and text[0] in ("'", '"') and text[-1] == text[0]:
        text = text[1:-1].strip()
    if not text or not text.isascii():
        raise IdentifierError("identifier must be nonempty ASCII")
    if text.isdecimal() and (text == "0" or not text.startswith("0")):
        if len(text) > 20 or int(text) >= 1 << 64:
            raise IdentifierError("integer identifier exceeds UInt64")
        value = int(text)
        return Identifier(Kind.UInt36 if value < 1 << 36 else Kind.UInt64, value)

    if not case_sensitive:
        text = text.upper()
    trial = text
    if not keep_spaces:
        trial = trial.replace(" ", "_")
    if not keep_dashes:
        trial = trial.replace("-", "_")
    if all("@" <= ch <= "_" for ch in trial):
        return Identifier(Kind.ASCII5, trial)
    if all(" " <= ch <= "_" for ch in text):
        return Identifier(Kind.ASCII6, text)
    return Identifier(Kind.ASCII7, text)


def plan(
    identifier: str,
    *,
    case_sensitive: bool = False,
    keep_spaces: bool = False,
    keep_dashes: bool = False,
) -> EncodingPlan:
    """Normalize once and choose the strongest scheme that fits."""
    stored = _select(
        identifier,
        case_sensitive=case_sensitive,
        keep_spaces=keep_spaces,
        keep_dashes=keep_dashes,
    )
    width = stored.kind.width
    if isinstance(stored.value, int):
        return _frame(stored, f"{stored.value:0{width}b}")
    offset = _OFFSETS[stored.kind]
    field = "".join(f"{ord(ch) - offset:0{width}b}" for ch in stored.value)
    if stored.kind is not Kind.ASCII6:
        field += "1"
    return _frame(stored, field)


class PayloadError(ValueError):
    """A detected watermark is not a valid TrustMarkID payload."""


def unpack(bits: str, scheme: Scheme) -> Identifier:
    """Recover the declared type directly, without renormalizing the value."""
    if len(bits) != scheme.capacity or set(bits) - {"0", "1"}:
        raise PayloadError("invalid protected bit string")
    if bits[:2] != _SELECTORS[scheme]:
        raise PayloadError("ECC scheme selector mismatch")
    code, field = bits[2:4], bits[4:]
    if code == _UNSIGNED:
        integer = _INTEGER_BY_SCHEME.get(scheme)
        if integer is None:
            raise PayloadError("incorrect integer width")
        return Identifier(integer, int(field, 2))

    kind = _TEXT_BY_CODE[code]
    width, offset = kind.width, _OFFSETS[kind]
    if kind is Kind.ASCII6:
        end = len(field) - len(field) % width
        if "1" in field[end:]:
            raise PayloadError("nonzero partial group")
        # Only whole trailing space groups can be discarded.
        while end and field[end - width : end] == "000000":
            end -= width
        if not end:
            raise PayloadError("empty ASCII6 value")
    else:
        end = field.rfind("1")
        if end <= 0 or end % width:
            raise PayloadError("missing or misaligned text terminator")
    value = "".join(
        chr(offset + int(field[i : i + width], 2)) for i in range(0, end, width)
    )
    return Identifier(kind, value)
