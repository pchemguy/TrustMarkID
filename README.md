# TrustMarkID

Use `tmid` to mark an image with a short identifier, check for a watermark, read the stored ID or attempt removal. TrustMarkID wraps [Adobe TrustMark](https://github.com/adobe/trustmark) model P. It uses binary payloads and selects the strongest supported error correction that fits.

## Installation

Use Python 3.11 or newer and Git. Run these commands from the repository root in a clean Python environment.

```console
python -m pip install .
tmid --help
```

The package installs Pillow, PyTorch dependencies and Adobe TrustMark from [Git revision 4c60b9fdb4](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac). This revision includes [Adobe’s BCH validation fix](https://github.com/adobe/trustmark/commit/d513671a8f22d89fd943ce39da6baff787a5ac45). Several builds identify themselves as `0.9.2`. Use [the experiment recorder](tools/README.md#recording-the-installed-trustmark-revision) to verify the installed Git revision or to test Adobe’s `main` branch.

The first image operation may download Adobe weights. Previewing an ID requires neither weights nor a real image.

## Previewing the stored ID

```console
tmid embed --dry-run missing.png acme-co
```

```json
{"identifier":"ACME_CO","encoding":"ASCII5","required_bits":40,"scheme":"BCH_SUPER"}
```

The preview ignores both paths. Its `identifier` is always a string. A plain decimal integer from `0` through `18446744073709551615` uses 36 or 64 value bits. Leading zeros make `007` a text ID. Use `--` before the positional arguments for an ID beginning with a hyphen.

The command trims outer whitespace, removes one matching pair of quotes and trims again. Text defaults to uppercase. Internal spaces and hyphens become underscores when that lets the whole string fit the ASCII5 alphabet. Otherwise both separators survive. Different inputs can produce the same stored value. Preview it before marking a copy.

| ID | Options | Stored value | Required bits | Scheme |
| --- | --- | --- | ---: | --- |
| `acme-co` | Default | `ACME_CO` | 40 | BCH_SUPER |
| `acme-co` | `--keep-dashes` | `ACME-CO` | 46 | BCH_5 |
| `acme co` | `--keep-spaces` | `ACME CO` | 46 | BCH_5 |
| `Acme-Co` | `--case-sensitive` | `Acme-Co` | 54 | BCH_5 |
| `a-b 7` | Default | `A-B 7` | 34 | BCH_SUPER |

You can combine the three switches. The [payload format](docs/dev/spec/PAYLOAD.md) allows up to 14 ASCII5, 11 ASCII6 or 10 ASCII7 characters. Oversized values fail before image access.

### TrustMarkID data type tags

The [ECC-protected payload](docs/dev/spec/PAYLOAD.md#framing) starts with four bits, `sstt`. The first two (`ss`) copy the last two bits of TrustMark's unprotected version field. These bits select the [ECC scheme](#inspecting-read-quality). The next two (`tt`) identify the data type. The identifier starts at the fifth bit.

| Type code `tt` | Protected prefixes `sstt` | Data type | Decimal input or character range | End bit required? |
| --- | --- | --- | --- | --- |
| `00` | `0000`, `0100`, `1000`, `1100` | `ASCII5` | `0x40`–`0x5F` (`@` through `_`) | Yes |
| `01` | `0001` | `UInt36` | `0` through `68719476735` | No |
| `01` | `1001` | `UInt64` | `68719476736` through `18446744073709551615` | No |
| `10` | `0010`, `0110`, `1010`, `1110` | `ASCII6` | `0x20`–`0x5F` (space through `_`) | No |
| `11` | `0011`, `0111`, `1011`, `1111` | `ASCII7` | `0x00`–`0x7F` (NUL through DEL) | Yes |

The integer code `01` uses the entire field after the prefix. `BCH_SUPER` provides 36 bits and `BCH_4` provides 64. The other schemes have no integer representation, so `0101` and `1101` are invalid prefixes. When embedding a decimal integer, TrustMarkID selects `UInt64` only above the `UInt36` maximum and rejects values above the `UInt64` maximum. All ranges are inclusive.

Prefix `0000` is valid for ASCII5 under `BCH_SUPER`. An entirely zero-filled payload is invalid because it lacks the ASCII5 end bit.

### Integer payload examples

TrustMarkID writes the four-bit prefix followed by the unsigned integer, most significant bit first. The value occupies every bit after the prefix, including any leading zeros. Neither integer type needs an end bit or trailing padding. Spaces separate groups of four bits for readability.

**UInt36.** The largest 36-bit integer is `68719476735` (2³⁶ − 1). All 36 value bits are set to `1`. With the prefix, the complete `BCH_SUPER` payload is 40 bits.

| Scheme + type (4 bits) | Integer value (36 bits) |
| --- | --- |
| `0001` | `1111 1111 1111 1111 1111 1111 1111 1111 1111` |

**UInt64.** The next integer, `68719476736` (2³⁶), needs 37 bits. TrustMarkID stores it in a 64-bit field with 27 leading zeros. With the prefix, the complete `BCH_4` payload is 68 bits.

| Scheme + type (4 bits) | Integer value (64 bits) |
| --- | --- |
| `1001` | `0000 0000 0000 0000 0000 0000 0001 0000 0000 0000 0000 0000 0000 0000 0000 0000` |

### How the decoder distinguishes text from padding

Each table shows a complete 40-bit `BCH_SUPER` payload. The first two bits of each prefix are `00` for this scheme. TrustMarkID fills any unused bits on the right with zeros. Spaces separate bit groups for readability.

**ASCII5 and ASCII7.** In ASCII5, `00000` encodes `@`. In ASCII7, `0000000` encodes NUL. Both are valid final characters. Without an end bit, `A` and `A@` would have identical zero-padded ASCII5 payloads.

The encoder appends a single `1` after the last character. In ASCII5, `A@` uses 10 bits for the characters and one end bit, leaving 25 bits for padding.

| Scheme + type (4 bits) | `A` (5 bits) | `@` (5 bits) | End bit | Padding (25 bits) |
| --- | --- | --- | --- | --- |
| `0000` | `00001` | `00000` | `1` | `00000 00000 00000 00000 00000` |

The decoder treats the rightmost `1` after the prefix as the end bit and discards it along with any following zeros. The bits between the prefix and the end bit must form one or more complete characters. This preserves the five zeros for `@`.

For an ASCII7 example, consider `A` followed by a NUL character.

| Scheme + type (4 bits) | `A` (7 bits) | NUL (7 bits) | End bit | Padding (21 bits) |
| --- | --- | --- | --- | --- |
| `0011` | `1000001` | `0000000` | `1` | `0000000 0000000 0000000` |

The decoder removes the rightmost `1` and the 21 zeros after it. The seven zeros immediately before that `1` remain part of the text. They decode to NUL, so `tmid read` prints `A\x00`.

**ASCII6.** The group `000000` encodes a space. TrustMarkID trims outer whitespace before encoding, even with `--keep-spaces`, so a stored ID cannot end in a space. This makes an end bit unnecessary.

The decoder reads six-bit groups starting immediately after the prefix. If a partial group remains, the decoder checks that it contains only zeros and discards it. It then removes whole `000000` groups from the end. At least one character must remain.

In ASCII6, `A 0` uses 18 bits for three characters, leaving 18 bits for padding.

| Scheme + type (4 bits) | `A` (6 bits) | Space (6 bits) | `0` (6 bits) | Padding (18 bits) |
| --- | --- | --- | --- | --- |
| `0010` | `100001` | `000000` | `010000` | `000000 000000 000000` |

The decoder discards the three trailing `000000` groups. It preserves the internal space and the four trailing zeros in the digit `0`.

## Marking a copy

```console
tmid embed source.png acme-co -o marked.png
tmid check marked.png
tmid read marked.png
tmid embed --keep-dashes --strength 0.8 source.png acme-co -o dashed.png
tmid read dashed.png
```

The first three commands print `verified`, `compatible` and `ACME_CO`. The last two print `verified` and `ACME-CO` on successful recovery. Strength defaults to `1.5`. The command passes a finite positive `--strength` unchanged to model P, which applies its own scaling.

## Image files

Supply an opaque, single-frame PNG or JPEG. The reader identifies the image by content. The writer applies EXIF orientation and creates an RGB copy at the oriented dimensions, omitting source metadata. Choose the format by the output suffix. `.png`, `.jpg` and `.jpeg` are accepted in any letter case.

```console
tmid embed photo.jpg 007 -o recipient.png
tmid embed source.png 007 -o recipient.jpg
tmid read recipient.jpg
```

PNG preserves the marked pixels. JPEG uses quality 95 and full chroma resolution (4:4:4). JPEG compression can change or destroy a mark, including during a later export. Embedding reopens the saved file and compares both type and value. A mismatch exits 1.

Existing paths are never overwritten. Files created before a failure remain on disk. Check the diagnostic for incomplete writes and retry with a new path.

## Attempting removal

```console
tmid remove marked.png -o cleaned.png
tmid check cleaned.png
```

Only `remove` requests the additional remover weights. It uses Adobe's default removal strength and does not require a readable ID. It writes a new file and inspects the saved pixels. Removal can change visible detail.

| Removal result | Exit | Meaning |
| --- | ---: | --- |
| `not-detected` | 0 | Model P found no watermark in the saved copy. This does not guarantee erasure. |
| `detected` | 1 | A watermark is still detectable, including a mark with an incompatible payload. The copy is kept. |

A failed inspection produces a diagnostic and exits 3 without reporting either outcome. An independent `check` may report either `compatible` or `incompatible` for a surviving mark.

## Interpreting the result

`tmid check` exits 0 after inspection and prints `compatible`, `incompatible` or `not-detected`. A compatible mark has a valid TrustMarkID payload. It cannot identify the author or authenticate an image. A negative result means model P did not detect a mark in this copy.

`tmid read` prints the stored ID and exits 0. It escapes a backslash as `\\` and each control character as `\xHH`. A missing or unsupported mark gives `not-detected` or `incompatible` on standard error and exits 1. Usage errors exit 2. Image or model failures exit 3.

## Inspecting read quality

Add `--stats` to either inspection command for one line of JSON. Omit `--stats` for plain text.

```console
tmid check --stats marked.png
tmid read --stats recipient.jpg
```

Both commands return `status`, `scheme` and `stats`. Only `read` includes `identifier` and `encoding`. Here is an illustrative result for a compressed copy.

```json
{"status":"compatible","scheme":"BCH_SUPER","identifier":"007","encoding":"ASCII6","stats":{"mean_abs_logit":7.1,"p10_abs_logit":2.3,"schema_min_abs_logit":7.4,"corrected_bits":3,"correction_capacity":8,"ecc_utilization":0.375,"reencoding_distance":3}}
```

A **logit** is the raw, signed score that model P produces for one bit. Before error correction, TrustMark converts each of the 100 decoder scores to `1` if it is positive and `0` otherwise.

| Field in `stats` | Interpretation |
| --- | --- |
| `mean_abs_logit` | Mean of the 100 absolute decoder scores. |
| `p10_abs_logit` | 10th percentile of the 100 absolute decoder scores, calculated by linear interpolation. |
| `schema_min_abs_logit` | Smaller of the two absolute decoder scores for the bits that select the ECC scheme. |
| `corrected_bits` | Number of bits the BCH decoder corrected in the 96 payload and ECC bits, including any correction to the protected prefix. |
| `correction_capacity` | Maximum number of bit errors the detected scheme can correct. |
| `ecc_utilization` | Fraction of the limit used. Three corrections out of eight give 0.375, or 37.5%. |
| `reencoding_distance` | Number of positions that differ between the 96 observed payload and ECC bits and the 96 bits regenerated from the recovered binary payload. |

### Interpreting re-encoding distance

TrustMarkID takes the hard bit decisions from the same model pass that produced the result. It runs Adobe’s binary encoder on the entire recovered payload under the detected scheme, keeping the prefix, identifier, end bit and padding exactly as recovered. It compares the two packets bit by bit, excluding all four version bits. This Hamming distance ranges from 0 to 96. No image is rewritten and no second model pass is needed.

For example, if one payload bit and two ECC bits differ, `reencoding_distance` is 3. A consistent BCH correction also reports `corrected_bits` of 3. The two numbers are computed independently. A mismatch flags an inconsistency and leaves the reported status unchanged. Zero distance means the observed protected bits already match the regenerated packet. Even a perfect match can occur on an [unmarked image](docs/dev/reports/synthetic_false_positives/2026-12-19-03-bch-validation/README.md) or for a different ID.

### ECC schemes and capacity

In each 100-bit TrustMark watermark, the payload and ECC bits always add up to 96. The ECC-protected payload contains the [four-bit prefix](#trustmarkid-data-type-tags) and the identifier field. Subtract the two scheme bits and two type bits from payload capacity to get identifier capacity.

The final four bits of the watermark form TrustMark's separate version field, which ECC does not protect. [Adobe's decoder](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L60-L100) ignores the first two version bits and uses only the last two to select the ECC scheme. In the table, each `x` represents an ignored bit that can be either `0` or `1`.

The last three columns show the maximum number of characters that fit in each scheme. ASCII5 and ASCII7 reserve one bit to mark the end of the text. ASCII6 uses no end bit. Any unused bits are zero padding.

| Version bits | ECC scheme | Protected `ss` | Payload capacity (bits) | Identifier capacity (bits) | ECC bits | Correction capacity (bits) | Integer type | ASCII5 max | ASCII6 max | ASCII7 max |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| `xx00` | `BCH_SUPER` | `00` | 40 | 36 | 56 | 8 | `UInt36` | 7 | 6 | 5 |
| `xx01` | `BCH_5` | `01` | 61 | 57 | 35 | 5 | — | 11 | 9 | 8 |
| `xx10` | `BCH_4` | `10` | 68 | 64 | 28 | 4 | `UInt64` | 12 | 10 | 9 |
| `xx11` | `BCH_3` | `11` | 75 | 71 | 21 | 3 | — | 14 | 11 | 10 |

Adobe uses the unprotected selector to choose a BCH decoder. When Adobe detects a mark, TrustMarkID compares the recovered `ss` with that decoder's selector. A mismatch in either bit or both bits gives `incompatible`. For example, a detected `BCH_3` mark requires `11`. A recovered `00` fails the check even if BCH decoding succeeds.

This comparison detects a changed selector when the protected copy is intact. It cannot repair the selector. Adobe may fail to detect a mark or recover a different payload whose selector happens to match. The correction count describes only the selected BCH decoder's work.

Larger absolute scores indicate stronger model preferences. These measurements cannot give a probability that the ID is correct.

A successful BCH decode with a known scheme reports all four BCH measurements even when the selectors disagree or the payload is otherwise incompatible. With no detection or an unknown scheme, `scheme`, `corrected_bits`, `correction_capacity`, `ecc_utilization` and `reencoding_distance` are `null`. The three signal measurements remain available.

A completed `check --stats` exits 0. If `read --stats` cannot return an ID, it emits the JSON record with null ID and encoding and exits 1. Errors exit 2 or 3 with a diagnostic on standard error and no JSON. Measurement uses the current Adobe decoder internals in the same inference. A missing or malformed measurement causes a processing error.

To test for false detections, [generate unmarked PNG and JPEG controls](tools/README.md#generating-unmarked-controls).

See the [project brief](docs/dev/PROJECT.md) for the intended scope. Development uses [SDD Manager](SDD-MANAGER.md). See the [AI-assisted development disclosure](AI_DISCLOSURE.md).
