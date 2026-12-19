# ASCII6 phase review

**Pass.** [Type report](README.md) | [Wrong IDs](cases.md) | [Protocol](../plan/FEATURE-SPEC.md) | [Checksums](SHA256SUMS.txt)

All five wrong IDs that passed both checks came from correctly read PNGs. Four preserved the type and all preserved the scheme. For [seed 25008406](cases.md#jpeg-30), the quality 30 JPEG differed from the embedded codeword at 11 protected positions. The decoder reported three corrections out of four because the observed packet lay only three bits from a different valid codeword. The upper bits were zero.

## Evidence

- [T-074 BCH_SUPER](https://github.com/pchemguy/TrustMarkID/commit/ef8992a302789bcb0eb10fd6133fc812f6294eda) · [Issue 128](https://github.com/pchemguy/TrustMarkID/issues/128) · [Observations](BCH_SUPER/)
- [T-075 BCH_5](https://github.com/pchemguy/TrustMarkID/commit/f129dfc6a885adaebb8dca5c1a2ac46a8bf9b408) · [Issue 129](https://github.com/pchemguy/TrustMarkID/issues/129) · [Observations](BCH_5/)
- [T-076 BCH_4](https://github.com/pchemguy/TrustMarkID/commit/ac174ed28ab2777d66913ff6aa8b3f81ee2a8a46) · [Issue 130](https://github.com/pchemguy/TrustMarkID/issues/130) · [Observations](BCH_4/)
- [T-077 BCH_3](https://github.com/pchemguy/TrustMarkID/commit/98223c85ae20aa7323e2364f15f730b010f24b74) · [Issue 131](https://github.com/pchemguy/TrustMarkID/issues/131) · [Observations](BCH_3/)

The [delivery milestone](https://github.com/pchemguy/TrustMarkID/milestone/39) is closed. Verified the completed state and published evidence on all four issues individually. Each task commit contains its measurements, audit records and initial checkoff. The [plan](../plan/FEATURE-PLAN.md) defines the phase exits.

## Verification

There were 32,961 correct reads, 159 wrong IDs, 946 incompatible results and 47,854 undetected files. All 159 wrong IDs reproduced. Requiring spare capacity caught 153. The upper-bit check caught one additional error at a cost of 540 more correct reads. In the subset of 53,725 JPEGs with a correct PNG, the corresponding cost was 514 more correct reads for one additional error.

The four schemes used disjoint quarters of each image family, with 640 seeds per family and scheme. All 10,240 PNG source hashes matched the control. The independent audit checked 81,920 unique file hashes, six-bit values and zero padding, the version and protected fields, first failures, correction counts, policy outcomes and the conditional JPEG denominator.

The review checked the [runner](../../../../../tools/recovery/run.py) and [analysis](../../../../../tools/recovery/analysis.py) against the sampling, packet replay, checkpoint and reporting requirements. Reading a marked PNG never gates inclusion of its JPEGs in the full sample. Each saved block has a digest and a matching record of the inputs. The two codeword comparisons remain distinct.

Regenerating the report from a clean copy reproduced all six output files byte for byte. All 94 checksums passed. The recovery tests and selected codec, model adapter, operations, CLI and provenance tests passed. Ruff, formatting and mypy checks passed. No unresolved finding blocks integration.

## Limits

Results describe these synthetic images, identifier lengths, model P at strength 1.5 and one JPEG encoder. The filters run offline. The product and release history are unchanged.
