# TrustMarkID

## Project scope

TrustMarkID is a Python wrapper around [Adobe TrustMark](https://github.com/adobe/trustmark) for marking images with short identifiers. Its primary interface is a command-line tool for detecting, reading, embedding and removing watermarks. Given an identifier, TrustMarkID selects a binary representation and the strongest error correction that can accommodate it.

Use model variant `P` for all operations. Enable error correction and use binary mode for both encoding and decoding. Pass the embedding strength directly to TrustMark as `WM_STRENGTH`, with a default of `1.5` and a `--strength` override.

### Command-line interface

| Command                    | Behavior                                                                                                                                                                                                                                                         |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `check IMAGE`              | Report one of three outcomes — no model-P watermark detected, compatible TrustMarkID payload, or detected watermark with an unsupported or malformed payload.                                                                                                    |
| `read IMAGE`               | Return the stored identifier for a compatible payload. Report other outcomes without guessing a value.                                                                                                                                                           |
| `embed IMAGE ID -o OUTPUT` | Embed the identifier in a new image. Reopen the saved image and verify that the decoded type and value match the intended result. With `--dry-run`, report the normalized identifier, selected encoding, required bits, and ECC scheme without actual embedding. |
| `remove IMAGE -o OUTPUT`   | Attempt to remove a model-P watermark from a copy. Reopen the saved image and report whether a watermark is still detectable.                                                                                                                                    |

Keep the source image unchanged. Report processing errors separately from detection results. A successful read establishes format compatibility. It cannot establish who embedded the identifier or whether the image is authentic.

### Identifier handling

1. Trim leading and trailing whitespace. Remove one matching pair of outer single or double quotes, if present, then trim again. Reject an empty result or any remaining non-ASCII character.
2. Give integers priority. If the entire identifier is `0` or a sequence of decimal digits starting with `1`–`9`, use UInt36 for values below 2³⁶ and UInt64 for the remaining values below 2⁶⁴. Reject overflow. Treat identifiers such as `007` as text so that leading zeros survive.
3. For text, uppercase ASCII letters unless `--case-sensitive` is set.
4. Try ASCII5. Replace spaces (`0x20`) with underscores unless `--keep-spaces` is set. Do the same for hyphens (`0x2D`) unless `--keep-dashes` is set. Keep these substitutions only if the entire result fits the ASCII5 alphabet.
5. If ASCII5 cannot represent the result, restore the original separators and use ASCII6 if possible, otherwise ASCII7.
6. Reject any payload that exceeds the largest protected capacity. Never truncate it or disable error correction.

Reading returns the stored form. Under the defaults, `acme-co`, `ACME CO` and `ACME_CO` all produce `ACME_CO`. Use the preservation switches when those distinctions matter. The switches never override the initial trimming step.

## Proposed binary format

The first four bits of the **protected payload** identify the data type. TrustMark manages its own schema and error-correction bits separately. Write the tag and each value most significant bit first. Reserve unassigned tags for future use.

| Tag | Type | Value encoding |
| --- | --- | --- |
| `0001` | UInt36 | Exactly 36 bits, unsigned |
| `0010` | UInt64 | Exactly 64 bits, unsigned |
| `0101` | ASCII5 | `0x40–0x5F`, subtract `0x40` and write 5 bits per character |
| `0110` | ASCII6 | `0x20–0x5F`, subtract `0x20` and write 6 bits per character |
| `0111` | ASCII7 | `0x00–0x7F`, write 7 bits per character |

**ASCII5 and ASCII7.** Append a single `1` bit after the last character, then pad on the right with zeros. On read, remove the trailing zeros and the final `1` bit before splitting the remaining data into characters. This preserves trailing zero-valued characters, including `@` in ASCII5.

**ASCII6.** Pad on the right with zeros. Discard any partial final group after checking that its bits are zero, then discard trailing all-zero groups. Each such group represents a space, which trimming excludes at the end of an identifier. This lets six characters fit in 40 bits including the tag.

**Integers.** Left-pad the unsigned value with zeros to its declared width. Both integer types exactly fill their selected protected payload.

### Error correction

Count the tag, value and any end bit before padding. Select the first row that fits. The character limits account for all framing overhead. On read, use the schema detected by TrustMark and reject malformed lengths, missing required end bits, invalid padding or empty values.

| TrustMark scheme | Protected bits | Bits after tag | ASCII5 chars | ASCII6 chars | ASCII7 chars | Integer selected |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `BCH_SUPER` | 40 | 36 | 7 | 6 | 5 | UInt36 |
| `BCH_5` | 61 | 57 | 11 | 9 | 8 | — |
| `BCH_4` | 68 | 64 | 12 | 10 | 9 | UInt64 |
| `BCH_3` | 75 | 71 | 14 | 11 | 10 | — |

### Acceptance examples

| Input | Switch | Stored identifier | Encoding | Scheme |
| --- | --- | --- | --- | --- |
| `" acme-co "` | Default | `ACME_CO` | ASCII5 | `BCH_SUPER` |
| `acme co` | `--keep-spaces` | `ACME CO` | ASCII6 | `BCH_5` |
| `acme-co` | `--keep-dashes` | `ACME-CO` | ASCII6 | `BCH_5` |
| `acme-7` | Default | `ACME-7` | ASCII6 | `BCH_SUPER` |
| `Acme-Co` | `--case-sensitive` | `Acme-Co` | ASCII7 | `BCH_5` |
| `A@` | Default | `A@` | ASCII5 | `BCH_SUPER` |
| `007` | Default | `007` | ASCII6 | `BCH_SUPER` |
| `68719476735` | Default | `68719476735` | UInt36 | `BCH_SUPER` |
| `68719476736` | Default | `68719476736` | UInt64 | `BCH_4` |
| `ABCDEFGHIJKLMN` | Default | `ABCDEFGHIJKLMN` | ASCII5 | `BCH_3` |
| `012345678901` | Default | Reject, requires 76 bits as text | — | — |

### Upstream references

Adobe documents the [model variants and protected capacities](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/CONFIG.md). The Python implementation [scales the strength internally for model P](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L465-L487) and [truncates or zero-pads binary input to the selected capacity](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L118-L125). TrustMarkID must check the length before passing the payload to TrustMark.
