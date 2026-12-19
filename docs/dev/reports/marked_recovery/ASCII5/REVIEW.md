# ASCII5 phase review

**Pass.** [Type report](README.md) | [Wrong IDs](cases.md) | [Protocol](../plan/FEATURE-SPEC.md) | [Checksums](SHA256SUMS.txt)

BCH_3 accounted for 200 of the 256 wrong IDs and all four that passed both checks. One was a PNG. The texture family yielded 81 wrong IDs and only 69 correct reads. Conditioning on a correct PNG changes the question. Among those JPEGs, requiring zero upper bits in addition to spare ECC capacity removed three more wrong IDs at a cost of 539 more correct reads.

## Evidence

- [T-069 BCH_SUPER](https://github.com/pchemguy/TrustMarkID/commit/e575eaf75673bf23713561d404492606b2794415) · [Issue 123](https://github.com/pchemguy/TrustMarkID/issues/123) · [Observations](BCH_SUPER/)
- [T-070 BCH_5](https://github.com/pchemguy/TrustMarkID/commit/94dbeeabec672c416c6130eaaa7b07e0b527b0d6) · [Issue 124](https://github.com/pchemguy/TrustMarkID/issues/124) · [Observations](BCH_5/)
- [T-071 BCH_4](https://github.com/pchemguy/TrustMarkID/commit/295cc6c99cb1ccb74456a2d9ef1b99cc7e2a1c65) · [Issue 125](https://github.com/pchemguy/TrustMarkID/issues/125) · [Observations](BCH_4/)
- [T-072 BCH_3](https://github.com/pchemguy/TrustMarkID/commit/75ecdf76383af536df530377a215c8b6557f9b27) · [Issue 126](https://github.com/pchemguy/TrustMarkID/issues/126) · [Observations](BCH_3/)

[Delivery milestone 11.1](https://github.com/pchemguy/TrustMarkID/milestone/37) closed after the result and initial checkoffs were published. The review verifies the delivery commit sequence and the report contents against the [plan](../plan/FEATURE-PLAN.md).

## Verification

- Confirmed ten blocks per scheme, 10,240 unique source seeds, all four families and 81,920 distinct saved-file hashes. Every source matched the unmarked PNG digest before embedding.
- Verified all original payload bits independently from the input IDs and recalculated protected errors, upper bits and selector changes. The reader replayed every packet and regenerated all 256 wrong IDs for an exact second read.
- Reconciled 32960 correct, 256 wrong, 944 incompatible and 47760 undetected files. Checked the conditional JPEG cohort and all four policies against the primary records. The combined check lost 2181 correct reads and retained 4 wrong IDs.
- Rebuilt the type report without file changes. The data and report checksums matched. 383 passed across offline experiment tests and selected model adapter, operation, codec, CLI and provenance tests. Ruff, formatting and static type checks passed.

## Limits

The results describe paired synthetic images under a single model, strength and JPEG encoder. The checks do not establish performance on other sources. No filter or product change is included.
