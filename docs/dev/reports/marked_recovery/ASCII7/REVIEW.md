# ASCII7 phase review

**Pass.** [Type report](README.md) | [Wrong IDs](cases.md) | [Protocol](../plan/FEATURE-SPEC.md) | [Checksums](SHA256SUMS.txt)

Four ASCII7 wrong IDs survived both checks. Two appeared in texture PNGs. Two came from JPEGs with a correct PNG. [Seed 25008808 at quality 10](cases.md#jpeg-10) kept the same scheme and type despite eight protected bit errors. It used three of four corrections. [Seed 25001757 at quality 20](cases.md#jpeg-20) retained BCH_3 but changed to ASCII5. It used two of three corrections despite six errors against the original.

## Evidence

- [T-079 BCH_SUPER](https://github.com/pchemguy/TrustMarkID/commit/78e6e4a2bf16837d9448cd7a0b88c15be6715e82) · [Issue 133](https://github.com/pchemguy/TrustMarkID/issues/133) · [Observations](BCH_SUPER/)
- [T-080 BCH_5](https://github.com/pchemguy/TrustMarkID/commit/34abd5cf112481695f545d611b6392b9124ce7c7) · [Issue 134](https://github.com/pchemguy/TrustMarkID/issues/134) · [Observations](BCH_5/)
- [T-081 BCH_4](https://github.com/pchemguy/TrustMarkID/commit/4dfb465bfa2440587a1bab10d3f7eb99d9a95535) · [Issue 135](https://github.com/pchemguy/TrustMarkID/issues/135) · [Observations](BCH_4/)
- [T-082 BCH_3](https://github.com/pchemguy/TrustMarkID/commit/6e96725417cd938c8f32cb1dfdc1eb3ce6e682b9) · [Issue 136](https://github.com/pchemguy/TrustMarkID/issues/136) · [Observations](BCH_3/)

The [delivery milestone](https://github.com/pchemguy/TrustMarkID/milestone/41) is closed. Verified the completed state and published evidence on all four issues individually. Each task commit contains its measurements, audit records and initial checkoff. The [plan](../plan/FEATURE-PLAN.md) defines the phase exits.

## Verification

The 81,920 ASCII7 reads yielded 32,777 correct IDs, 238 wrong IDs on 233 sources, 848 incompatible results and 48,057 misses. All wrong cases reproduced. Requiring spare capacity caught 230 wrong IDs and discarded 1,607 correct reads. Requiring zero upper bits as well caught four more and discarded another 539. In the 53,613 JPEGs with a correct PNG, both checks together caught 174 of 176 wrong IDs and discarded 2,073 correct reads.

The audit verified 10,240 original source digests, four disjoint quarters of each family with 640 seeds per scheme, seven-bit characters, terminator and padding, both selectors, original bit errors and re-encoding distance. The ten checkpoint markers in each scheme matched their inputs, counts and compressed block digests.

The review checked the [runner](../../../../../tools/recovery/run.py) and [analysis](../../../../../tools/recovery/analysis.py) against the sampling, packet replay, checkpoint and reporting requirements. Reading a marked PNG never gates inclusion of its JPEGs in the full sample. Each saved block has a digest and a matching record of the inputs. The two codeword comparisons remain distinct.

Regenerating the report from a clean copy reproduced all six output files byte for byte. All 94 checksums passed. The recovery tests and selected codec, model adapter, operations, CLI and provenance tests passed. Ruff, formatting and mypy checks passed. No unresolved finding blocks integration.

## Combined verification

The [combined analysis](../README.md) uses all 14 cells, 51,200 embeddings and 409,600 distinct marked file digests. All five type manifests passed. The 81,920 matched triples of text observations agreed on seed, family, format and embedded scheme. The [unmarked comparison](../tables/controls.csv) uses 81,920 separate observations once. Neither validation runs nor previous marked studies contribute to the totals.

An independent SQLite aggregation of the archived decisions verified every group in the eight [combined tables](../tables/), including 2,040 outcome groups, 8,160 policy rows, 255 matched comparisons and 36 control rows. The check compared each wrong case to its source row and reproduced the 19 remaining cases. A clean rebuild with [combine.py](../../../../../tools/recovery/combine.py) produced byte-identical CSVs and [offline HTML](../TrustMarkID-recovery.html).

The offline recovery and product suites passed 418 tests including wheel installation. Five further live tests passed for an independent embedding, selector mismatches, statistics and BCH validation. Pytest reported a third-party AnyIO deprecation warning. Playwright 1.62.0 checked the local HTML offline in Chromium 158.0.8127.0 and Firefox 153.0 at 1320 × 950 and 390 × 844. Checks covered rule and sample changes, type, scheme, family and encoding filters, pagination, reset, search, the expanded packet comparison and the absence of external requests.

## Limits

Results describe these synthetic images, identifier lengths, model P at strength 1.5 and one JPEG encoder. The filters run offline. The product and release history are unchanged.
