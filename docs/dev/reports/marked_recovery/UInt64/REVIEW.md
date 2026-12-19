# UInt64 phase review

**Pass.** [Type report](README.md) | [Wrong IDs](cases.md) | [Protocol](../plan/FEATURE-SPEC.md) | [Checksums](SHA256SUMS.txt)

Among 158 wrong IDs, 114 retained the original scheme and type. The combined rule missed one wrong ID at JPEG 30 and three at JPEG 15. Three of those four JPEGs came from correctly recovered PNGs. On the JPEGs from such PNGs, adding the upper-bit requirement to the spare-capacity requirement removed no additional wrong ID and suppressed 372 additional correct readings.

## Evidence

- [T-067 BCH_4](https://github.com/pchemguy/TrustMarkID/commit/8db2e563b6d5d83db11fb3469dc6624fd87ad8d1) · [Issue 121](https://github.com/pchemguy/TrustMarkID/issues/121) · [Observations](BCH_4/)

[Delivery milestone 10.1](https://github.com/pchemguy/TrustMarkID/milestone/35) closed after the result and initial checkoffs were published. The review verifies the delivery commit sequence and the report contents against the [plan](../plan/FEATURE-PLAN.md).

## Verification

- Confirmed ten blocks per scheme, 10,240 unique source seeds, all four families and 81,920 distinct saved-file hashes. Every source matched the unmarked PNG digest before embedding.
- Verified all original payload bits independently from the input IDs and recalculated protected errors, upper bits and selector changes. The reader replayed every packet and regenerated all 158 wrong IDs for an exact second read.
- Reconciled 31822 correct, 158 wrong, 872 incompatible and 49068 undetected files. Checked the conditional JPEG cohort and all four policies against the primary records. The combined check lost 2161 correct reads and retained 4 wrong IDs.
- Rebuilt the type report without file changes. The data and report checksums matched. 383 passed across offline experiment tests and selected model adapter, operation, codec, CLI and provenance tests. Ruff, formatting and static type checks passed.

## A wrong integer that passes both checks

Seed 25002990 carries UInt64 value `6253187796535299674`. At JPEG 30 the recovered ID differs despite the same type, the correct raw version 0010 and a spare correction. JPEG 50 returns the exact ID with all four corrections used. A dash denotes no detection.

| Encoding | Recovered ID | Original errors | Corrections | Mean | P10 | Selector minimum |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| PNG | 6253187796535299674 | 0 | 0/4 | 11.5362 | 6.2256 | 10.4458 |
| JPEG 75 | 6253187796535299674 | 0 | 0/4 | 10.3351 | 3.8949 | 12.6415 |
| JPEG 50 | 6253187796535299674 | 4 | 4/4 | 7.8960 | 2.4087 | 8.3983 |
| JPEG 30 | 6253187796870827102 | 7 | 3/4 | 3.7752 | 0.7363 | 5.2145 |
| JPEG 20 | - | 8 | - | 3.3536 | 0.8007 | 0.0127 |
| JPEG 15 | - | 21 | - | 2.0548 | 0.2000 | 3.0109 |
| JPEG 10 | - | 51 | - | 0.3066 | 0.0341 | 0.0320 |
| JPEG 5 | - | 37 | - | 0.6753 | 0.1464 | 0.3191 |

## Limits

The results describe paired synthetic images under a single model, strength and JPEG encoder. The checks do not establish performance on other sources. No filter or product change is included.
