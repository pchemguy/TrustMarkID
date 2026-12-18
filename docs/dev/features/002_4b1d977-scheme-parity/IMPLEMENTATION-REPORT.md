# ECC scheme parity implementation

**Passed.** The [protected prefix](../../spec/PAYLOAD.md#framing) stores one parity bit and a three-bit type code. Both directions use the named ECC scheme. The protected value starts at index 4. Only a positive detection with a known scheme, matching parity and a valid typed field yields an identifier.

| Scope | Review and evidence |
| --- | --- |
| T-050 and T-051 | [Codec review](6.1.md) covers five data types, four schemes, reserved codes, width checks and 384 single-bit correction trials. |
| T-052 and T-053 | [Command review](6.2.md) covers ordinary and measured reads, both writers, a clean installation and independent Adobe reads of stored images. |
| T-054 | [Phase review](PHASE-REPORT.md) covers the full suite, cross-component checks and release readiness. |

## Verification

`TMID_LIVE=1 python -m pytest` passes all 333 tests, including 20 live cases. The environment uses Python 3.12.16, TrustMark 0.9.2 model P and PyTorch 2.7.1 on Linux CPU. The installed command accepts the boundary value `68719476736` in a `BCH_4` frame beginning with `1010`. The [mismatch fixture](../../../../tmid/tests/fixtures/parity-mismatch.png) yields `incompatible` with zero BCH corrections in this run.

A separate controlled check of the installed candidate supplies a frame with the high bit inverted to both inspection commands, their measured variants and both saved-copy checks. All 24 outcomes across the four schemes match the [command contract](../../SPEC.md#inspection). The source files stay intact. Both writers retain their output.

The [README](../../../../README.md) examples, specification vectors, package metadata, release notes and empty asset check agree with the tested format. Published artifact verification belongs to the [release procedure](../../PLAN.md#review-and-release).

## Limits

Parity tests agreement with the detected selector. Both selector bits can change together without changing parity. BCH decoding can fail or return a different valid frame. The check supplies no authenticity guarantee. Windows and GPU execution are untested.

## TODO

None.
