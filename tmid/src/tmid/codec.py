"""Encode identifiers for TrustMark's protected payload. No model or image imports."""

from dataclasses import dataclass
from enum import Enum


class IdentifierError(ValueError):
    """The supplied identifier cannot be represented."""


class Kind(Enum):
    UInt36 = "001"
    UInt64 = "010"
    ASCII5 = "101"
    ASCII6 = "110"
    ASCII7 = "111"


# Character width and the ASCII value represented by an all-zero group.
_TEXT = {Kind.ASCII5: (5, 64), Kind.ASCII6: (6, 32), Kind.ASCII7: (7, 0)}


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
    Scheme.BCH_SUPER: 0b00,
    Scheme.BCH_5: 0b01,
    Scheme.BCH_4: 0b10,
    Scheme.BCH_3: 0b11,
}


def _scheme_parity(scheme: Scheme) -> str:
    selector = _SELECTORS[scheme]
    return str((selector >> 1) ^ (selector & 1))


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
    # Count the parity bit before selection, then compute it for the chosen scheme.
    required = 4 + len(field)
    for scheme in Scheme:
        if required <= scheme.capacity:
            bits = _scheme_parity(scheme) + identifier.kind.value + field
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
    if isinstance(stored.value, int):
        width = 36 if stored.kind is Kind.UInt36 else 64
        return _frame(stored, f"{stored.value:0{width}b}")
    width, offset = _TEXT[stored.kind]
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
    if bits[0] != _scheme_parity(scheme):
        raise PayloadError("ECC scheme parity mismatch")
    try:
        kind = Kind(bits[1:4])
    except ValueError as e:
        raise PayloadError("unassigned type code") from e
    field = bits[4:]
    if kind in (Kind.UInt36, Kind.UInt64):
        if len(field) != (36 if kind is Kind.UInt36 else 64):
            raise PayloadError("incorrect integer width")
        return Identifier(kind, int(field, 2))
    width, offset = _TEXT[kind]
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
