# Protected selector contract

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-7--protected-scheme-selector) alone controls product tasks.

## Protected prefix

The first four bits of the protected payload are `sstt`. The encoder selects the strongest fitting scheme using the full four-bit count, value width and required end bit. `ss` copies the two low bits of the selected TrustMark version in transmitted order. Ignore the two high version bits marked `x`. `tt` is `00` for ASCII5, `01` for unsigned integer, `10` for ASCII6 and `11` for ASCII7.

| ECC scheme | Version bits | Protected `ss` | ASCII5 | Unsigned integer | ASCII6 | ASCII7 |
| --- | --- | --- | --- | --- | --- | --- |
| `BCH_SUPER` | `xx00` | `00` | `0000` | `0001` (UInt36) | `0010` | `0011` |
| `BCH_5` | `xx01` | `01` | `0100` | Invalid | `0110` | `0111` |
| `BCH_4` | `xx10` | `10` | `1000` | `1001` (UInt64) | `1010` | `1011` |
| `BCH_3` | `xx11` | `11` | `1100` | Invalid | `1110` | `1111` |

Require a binary string of exactly 40, 61, 68 or 75 bits according to the detected scheme. Compare both selector bits before interpreting the type. Use `01` only with `BCH_SUPER` or `BCH_4`. Consume the whole 36- or 64-bit unsigned field, including leading zeros, without inferring width from the value. For text, apply the [field rules](../../spec/PAYLOAD.md#reading-a-frame) from offset four. Prefixes `0101` and `1101` are invalid. An all-zero frame fails because ASCII5 requires an end bit.

## Classification

[Inspection](../../SPEC.md#inspection) checks the detection flag first. An unknown scheme, unequal selectors or invalid field on positive detection gives `incompatible`. No alternate parse, decoder retry or repair is allowed. Matching selectors do not guarantee that BCH recovered the intended payload. Even a two-bit selector error is detectable if the recovered copy is intact.

`check` exits 0 and reports the status. `read` exits 1 on incompatibility and writes only the status to standard error. Measured commands emit the [JSON record](../../SPEC.md#read-statistics) with the detected scheme and available statistics. Only measured `read` includes ID and encoding fields, both null on mismatch. Saved-copy inspection rejects a mismatched embed and reports `detected` for removal. Both exit 1 and retain the file. Processing failures remain separate.

## Acceptance

- Verify all 16 prefixes with matching selectors and every nonmatching selector at the detected width. Verify both integer boundaries, a small value in a full UInt64 field, malformed lengths, nonbinary input and all text endings and capacities.
- Hexadecimal `100000002A` represents UInt36 `42`. Hexadecimal `90000001000000000` represents UInt64 `68719476736`. The complete `BCH_SUPER` ASCII6 frame for `007` is `24105C0000`.
- Independently verify that the same `007` body uses prefixes `0010`, `0110`, `1010` and `1110`. Test a `00` to `11` disagreement on a valid body. Exercise successful and failed Adobe detections and CLI readback under compression without requiring a specific response at any JPEG quality.
