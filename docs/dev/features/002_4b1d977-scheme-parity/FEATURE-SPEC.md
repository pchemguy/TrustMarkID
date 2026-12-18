# ECC scheme parity contract

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-6--ecc-scheme-parity) alone controls product tasks.

## Protected prefix

The first four bits of each protected payload are `pttt`. The high bit `p` is the XOR of the final two unprotected TrustMark version bits. The three-bit type code `ttt` is `001` for UInt36, `010` for UInt64, `101` for ASCII5, `110` for ASCII6 and `111` for ASCII7. Codes `000`, `011` and `100` are reserved for either parity. Both leading version bits are ignored. The version field lies outside the 96-bit data and BCH block.

| Version | Detected scheme | p | Protected bits | Bits after prefix |
| --- | --- | ---: | ---: | ---: |
| `xx00` | BCH_SUPER | 0 | 40 | 36 |
| `xx01` | BCH_5 | 1 | 61 | 57 |
| `xx10` | BCH_4 | 1 | 68 | 64 |
| `xx11` | BCH_3 | 0 | 75 | 71 |

The [codec](FEATURE_DECOMPOSITION.md#codec) selects the strongest scheme with room for the prefix, value and required terminator. Encoding writes the selected scheme's parity. Decoding uses the scheme from Adobe. Require a binary string of exactly its protected capacity and matching parity before returning a typed value. The [value rules](../../spec/PAYLOAD.md#reading-a-frame) apply at offset four. No normalization, type inference or scheme retry occurs on read.

## Classification

A negative detection takes precedence. An unknown scheme, parity mismatch, reserved type or malformed field with a positive detection is `incompatible`. For a parity mismatch, `check` reports that status and exits 0. Plain `read` writes only the status to stderr and exits 1. With `--stats` both commands report the known scheme and six measurements. Only `read` includes `identifier` and `encoding`, both null. Apply the [command contract](../../SPEC.md#read-statistics) to all other outcomes.

On saved-copy inspection such a mismatch fails embedding verification. Removal reports a surviving detection. Both exit 1 and retain the new file. Processing failures retain their separate diagnostics and status. Dry runs use the full four-bit prefix count, with no additional fields or model load.

## Acceptance

- The 40-bit hexadecimal frame `100000002A` yields UInt36 `42`. The 68-bit frame `A0000001000000000` yields UInt64 `68719476736`. In each case flipping just the high bit invalidates the result.
- An ASCII6 `007` body under the four schemes takes prefixes `0110`, `1110`, `1110` and `0110` respectively. Validate each body at the full detected capacity even if a smaller scheme could encode the value.
- Check every reserved code under each scheme, both legal parity values across the type set and all text capacity boundaries. Exercise a one-bit mismatch on a valid frame for each scheme, including measured reads and saved-copy checks.
- A single changed selector bit toggles expected parity. A pair of changed selector bits preserves it. Adobe may fail or decode another codeword before inspection. Parity detects disagreement only when evaluated against the recovered prefix. It provides neither correction nor authenticity.
