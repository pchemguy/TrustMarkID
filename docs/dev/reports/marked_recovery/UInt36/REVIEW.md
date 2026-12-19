# UInt36 phase review

**Pass.** [Type report](README.md) | [Wrong IDs](cases.md) | [Protocol](../plan/FEATURE-SPEC.md) | [Checksums](SHA256SUMS.txt)

All 29 accepted wrong IDs changed the ECC scheme. Two survived both checks. [Seed 25005337 at JPEG 5](cases.md#jpeg-5) had a correct PNG, but 41 of the 96 protected decisions differed from the embedded packet. Adobe decoded an ASCII7 candidate under BCH_3 with version 0011 and two of three corrections. Seed 25009375 at JPEG 20 had no detected PNG and passed as ASCII7 under BCH_4 with three of four corrections. Both differ from the embedded UInt36 under BCH_SUPER. Among JPEGs from correct PNGs the upper-bit check added to the capacity rule caught no additional wrong ID and lost 797 additional correct reads.

## Evidence

- [T-065 BCH_SUPER](https://github.com/pchemguy/TrustMarkID/commit/47023bd57fdd4833a6e53ad87c251c91531bd246) · [Issue 119](https://github.com/pchemguy/TrustMarkID/issues/119) · [Observations](BCH_SUPER/)

[Delivery milestone 9.1](https://github.com/pchemguy/TrustMarkID/milestone/33) closed after the result and initial checkoffs were published. The review verifies the delivery commit sequence and the report contents against the [plan](../plan/FEATURE-PLAN.md).

## Verification

- Confirmed ten blocks per scheme, 10,240 unique source seeds, all four families and 81,920 distinct saved-file hashes. Every source matched the unmarked PNG digest before embedding.
- Verified all original payload bits independently from the input IDs and recalculated protected errors, upper bits and selector changes. The reader replayed every packet and regenerated all 29 wrong IDs for an exact second read.
- Reconciled 36298 correct, 29 wrong, 442 incompatible and 45151 undetected files. Checked the conditional JPEG cohort and all four policies against the primary records. The combined check lost 1823 correct reads and retained 2 wrong IDs.
- Rebuilt the type report without file changes. The data and report checksums matched. 383 passed across offline experiment tests and selected model adapter, operation, codec, CLI and provenance tests. Ruff, formatting and static type checks passed.

## Limits

The results describe paired synthetic images under a single model, strength and JPEG encoder. The checks do not establish performance on other sources. No filter or product change is included.
