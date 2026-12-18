# TrustMarkID identifier format

The [identifier codec](../DECOMPOSITION.md#identifier-codec) converts one input string into an encoding plan. The plan contains the exact identifier that [`tmid read`](../SPEC.md#command-results) must recover. The protected payload consists of a four-bit prefix, the value, an end bit where required and any right padding. Adobe TrustMark supplies the scheme and error correction bits separately.

## Choosing the stored identifier

1. Strip outer whitespace as defined by Python `str.strip()`. If at least two characters remain and the first and last are matching quotes (`'` or `"`), remove just that pair. Strip again. Reject an empty result or any remaining character outside ASCII. Shell quoting has already taken place.
2. Treat a full match of `0|[1-9][0-9]*` as an unsigned decimal integer. Choose UInt36 for 0 through 68,719,476,735 and UInt64 for 68,719,476,736 through 18,446,744,073,709,551,615. Reject larger integers even if the digit string is too long for a host conversion routine. Signs, internal separators and extra leading zeros make the input text.
3. For text, uppercase ASCII letters unless `--case-sensitive` is present. In a trial copy replace each space (`0x20`) with `_` unless `--keep-spaces` is set. Replace each hyphen (`0x2D`) with `_` unless `--keep-dashes` is set.
4. Use the trial copy if every character fits ASCII5. Otherwise discard **all** trial substitutions, retain the case decision and use ASCII6 if every character fits, else ASCII7. The switches combine independently and cannot preserve whitespace removed in step 1.

`plan` raises `IdentifierError` for every rejected input, including integer overflow.

For example, `acme-co`, `ACME CO` and `ACME_CO` all yield `ACME_CO` by default. In `a-b 7`, the digit rules out ASCII5. Both separators survive and the result is `A-B 7`.

## Framing

Write each field most significant bit first. The first four protected bits are `sstt`. The pair `ss` copies the last two bits of the selected TrustMark version. The pair `tt` identifies the data type. The value field begins at bit index 4.

Count the four prefix bits, the value and any end bit before padding. For text, `n` is the number of stored characters.

| Type code `tt` | Kind | Value field | End bit | Required bits |
| --- | --- | --- | --- | ---: |
| `00` | ASCII5 | `0x40`–`0x5F`, subtract `0x40` and write 5 bits each | `1` | `5 + 5n` |
| `01` | UInt36 | Unsigned, exactly 36 bits under `BCH_SUPER` | None | 40 |
| `01` | UInt64 | Unsigned, exactly 64 bits under `BCH_4` | None | 68 |
| `10` | ASCII6 | `0x20`–`0x5F`, subtract `0x20` and write 6 bits each | None | `4 + 6n` |
| `11` | ASCII7 | `0x00`–`0x7F`, write 7 bits each | `1` | `5 + 7n` |

Use the first [protected capacity](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/CONFIG.md#L49-L60) in the table that covers the required count. If none fits, raise `IdentifierError` with that count and the 75-bit limit. Never truncate, drop an end bit or disable error correction.

| Scheme | Payload bits | ECC bits | After prefix | ASCII5 max | ASCII6 max | ASCII7 max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `BCH_SUPER` | 40 | 56 | 36 | 7 | 6 | 5 |
| `BCH_5` | 61 | 35 | 57 | 11 | 9 | 8 |
| `BCH_4` | 68 | 28 | 64 | 12 | 10 | 9 |
| `BCH_3` | 75 | 21 | 71 | 14 | 11 | 10 |

The 100-bit packet consists of 96 payload and BCH bits followed by four unprotected TrustMark version bits. [Adobe's decoder](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L60-L100) ignores the two bits marked `x`. The table gives the complete four-bit prefix for each legal combination.

| ECC scheme | Version bits | Protected `ss` | ASCII5 | Unsigned integer | ASCII6 | ASCII7 |
| --- | --- | --- | --- | --- | --- | --- |
| `BCH_SUPER` | `xx00` | `00` | `0000` | `0001` (UInt36) | `0010` | `0011` |
| `BCH_5` | `xx01` | `01` | `0100` | Invalid | `0110` | `0111` |
| `BCH_4` | `xx10` | `10` | `1000` | `1001` (UInt64) | `1010` | `1011` |
| `BCH_3` | `xx11` | `11` | `1100` | Invalid | `1110` | `1111` |

Write the prefix, the field with all leading zeros and any required end bit. Pad on the right with zeros to the exact capacity. Each integer fills that capacity. Prefixes `0101` and `1101` would give 57- and 71-bit integer fields, respectively, so both are invalid.

## Reading a frame

`unpack` accepts only a binary string of exactly the detected scheme's capacity. Check `bits[:2]` for exact equality with the two-bit selector of the detected scheme before interpreting `bits[2:4]`. Reject invalid syntax or length, unequal selectors, an unsupported integer width or a malformed field with `PayloadError`. Apply no alternate interpretation or retry. The [inspection operation](../SPEC.md#inspection) handles negative detections and unknown schemes before calling `unpack`.

- **UInt36 and UInt64** share code `01`. Select UInt36 under `BCH_SUPER` and UInt64 under `BCH_4`. Reject `01` under either other scheme. Read the whole field as unsigned and keep its declared width, including for zero.
- **ASCII5 and ASCII7** use the rightmost `1` after the prefix as the end bit. Drop it and all following zeros. Reject a missing end bit, zero characters or a remaining length that is not a multiple of the character width. Retain zero-valued characters before the end bit.
- **ASCII6** starts six-bit groups immediately after the prefix. Require every bit of any incomplete final group to be zero and discard that partial group. Strip trailing complete `000000` groups, then require at least one complete group. Each stripped group would represent a trailing space, which input trimming excludes. Keep internal zero groups.

Add the corresponding offset to each text group. Return the declared kind and the decoded value directly, even if a fresh encoding would select a different kind or scheme. Never trim, uppercase or reinterpret digits on read. A bit error that produces another valid frame can pass these checks.

## Acceptance examples

These are identifier arguments as received by `plan`. A dash in the options column means defaults.

| Input | Options | Stored value | Kind | Bits | Scheme |
| --- | --- | --- | --- | ---: | --- |
| `" acme-co "` | — | `ACME_CO` | ASCII5 | 40 | `BCH_SUPER` |
| `acme co` | `--keep-spaces` | `ACME CO` | ASCII6 | 46 | `BCH_5` |
| `acme-co` | `--keep-dashes` | `ACME-CO` | ASCII6 | 46 | `BCH_5` |
| `acme-7` | — | `ACME-7` | ASCII6 | 40 | `BCH_SUPER` |
| `Acme-Co` | `--case-sensitive` | `Acme-Co` | ASCII7 | 54 | `BCH_5` |
| `A@` | — | `A@` | ASCII5 | 15 | `BCH_SUPER` |
| `007` | — | `007` | ASCII6 | 22 | `BCH_SUPER` |
| `68719476735` | — | `68719476735` | UInt36 | 40 | `BCH_SUPER` |
| `68719476736` | — | `68719476736` | UInt64 | 68 | `BCH_4` |
| `ABCDEFGHIJKLMN` | — | `ABCDEFGHIJKLMN` | ASCII5 | 75 | `BCH_3` |
| `012345678901` | — | Rejected | ASCII6 | 76 | — |

`0` selects UInt36. `18446744073709551615` selects UInt64 and `18446744073709551616` fails. `" "`, a lone non-ASCII letter and a fifteenth ASCII5 character also fail. With all three preservation switches, `" a-b c "` yields `a-b c` in ASCII7.

### Fixed frames

Each hexadecimal digit below represents four consecutive bits of a complete 40-bit `BCH_SUPER` payload. The adapter receives the expanded binary string. These examples distinguish data from padding without relying on an encoder and decoder agreeing with each other.

| Hex | Expected result | Boundary |
| --- | --- | --- |
| `1000000000` | UInt36 `0` | All value bits are zero. |
| `0082000000` | ASCII5 `A@` | The final `00000` is data before the end bit. |
| `24105C0000` | ASCII6 `007` | Leading zeros are text. |
| `2863B65348` | ASCII6 `ACME-(` | The final `001000` is a complete character. Its `1000` suffix has no special meaning. |
| `3820200000` | ASCII7 `A` followed by NUL | The end bit follows all seven zero bits of NUL. |
| `0000000000` | Invalid | Missing ASCII5 end bit. |
| `0800000000` | Invalid | The ASCII5 end bit immediately follows the prefix. |
| `2000000000` | Invalid | Only ASCII6 padding remains. |

For `BCH_5`, the 61-bit ASCII6 frame for `007` consists of hexadecimal `64105C0000` followed by 21 zero bits. The last three bits form a partial group. Setting any of them to `1` makes the frame invalid.

For `BCH_4`, hexadecimal `90000001000000000` is the complete 68-bit frame for UInt64 `68719476736`. A protected selector of `11` or `01` disagrees with `10` and fails before the type check. Never round a payload up to a whole number of bytes.

Changing either selector bit or both changes the required protected copy. Adobe chooses a decoder before TrustMarkID sees the payload. A decoder can fail or yield a different valid frame. This comparison cannot repair the selector, guarantee recovery or establish authenticity.
