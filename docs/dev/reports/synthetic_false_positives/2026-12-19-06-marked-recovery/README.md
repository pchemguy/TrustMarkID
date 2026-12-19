# Incorrect IDs that pass TrustMarkID validation

19 December 2026 · Model P · Strength 1.5 · TrustMarkID 0.8.0 · [Adobe commit 4c60b9fdb4](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac)

[Interactive comparison](TrustMarkID-marked-recovery.html) · [Every wrong ID](cases.md) · [Wrong reads and cutoff decisions](evidence/wrong.csv) · [Report index](../README.md)

**TrustMarkID returned a valid but incorrect ID for 169 of 31,942 accepted reads (0.529%).** Each wrong read came from a different source. The experiment used 10,240 distinct marked sources in ten sets, with one PNG and six JPEGs per source. Across the 71,680 files, 31,773 reads matched the embedded ID, 169 returned a different ID, 813 were incompatible and 38,925 had no detection.

**The P10 cutoff of 0.5 caught 88 of 169 wrong reads (52.1%) and discarded 35 correct reads (0.11%).** It left 81 wrong IDs, 74 of which retained the original ECC scheme and type. Its performance depended on whether the original marked PNG decoded correctly. Among JPEGs from verified PNGs, it caught only 41 of 120 wrong reads (34.2%).

Use these scores to flag questionable reads for review. A high score alone cannot establish which ID was embedded. The [unmarked controls](../2026-12-19-05-logit-distributions/README.md) measure a separate problem, accepting an ID when no watermark was embedded.

## A wrong integer that passed every proposed cutoff

[Set 02, seed 24020572](cases.md#run-02) carries the `UInt64` value `2090644675134126690`. Adobe selected `BCH_4` for all three files below. At JPEG quality 30, TrustMarkID returned a different, valid 19-digit integer. Repeating the embedding and read through the CLI reproduced the result.

| File | Recovered UInt64 | Errors against original | Re-encoding distance | Mean | P10 | Scheme |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| PNG | `2090644675134126690` | 1 | 1 | 10.12226 | 4.41138 | 10.42937 |
| JPEG 50 | `2090644675134126690` | 4 | 4 | 9.05069 | 3.68852 | 10.64230 |
| JPEG 30 | `2091770605105609378` | 5 | 4 | 6.09156 | 2.29575 | 2.88682 |

For JPEG 30, the original and recovered codewords differ in **nine** of the 96 protected positions. The JPEG 30 decisions were five bits from the original codeword and four from the other codeword. The latter falls within the four-bit correction capacity. The decoder reported four corrections, and re-encoding the recovered payload also gave distance four. Comparing against the known original reveals the five actual errors. The ECC selector stayed correct.

## Proposed cutoffs

The [score study](../2026-12-19-05-logit-distributions/README.md) supplied the thresholds before this experiment. Mean (`mean_abs_logit`) and P10 (`p10_abs_logit`) are the mean and 10th percentile of the magnitudes of all 100 decoder scores in one file. Scheme (`schema_min_abs_logit`) is the smaller of the two absolute scores for the bits selecting the ECC scheme.

Each rule acts on accepted reads and retains scores equal to the minimum. “Wrong removed” counts wrong IDs caught. “Correct lost” counts correct IDs the rule would suppress. “Wrong / kept” divides remaining wrong reads by **all remaining accepted reads**. Combined rules require every listed minimum. The joint mean and P10 test at 0.5 is an additional comparison. The full-capacity check and overlap limits below are exploratory.

| Minimum required | Wrong removed | % of wrong | Correct lost | % of correct | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No cutoff | 0 | 0.0% | 0 | 0.00% | 169 | 0.529% |
| Mean ≥ 0.5 | 16 | 9.5% | 0 | 0.00% | 153 | 0.479% |
| P10 ≥ 0.05 | 12 | 7.1% | 0 | 0.00% | 157 | 0.492% |
| Scheme ≥ 0.5 | 44 | 26.0% | 310 | 0.98% | 125 | 0.396% |
| All three minima above | 44 | 26.0% | 310 | 0.98% | 125 | 0.396% |
| **P10 ≥ 0.5** | 88 | 52.1% | 35 | 0.11% | 81 | 0.255% |
| Mean ≥ 0.5 and P10 ≥ 0.5 | 88 | 52.1% | 35 | 0.11% | 81 | 0.255% |
| Mean ≥ 1 | 34 | 20.1% | 0 | 0.00% | 135 | 0.423% |
| Mean ≥ 2 | 74 | 43.8% | 11 | 0.03% | 95 | 0.298% |
| Mean ≥ 3 | 97 | 57.4% | 83 | 0.26% | 72 | 0.227% |
| Mean ≥ 5.25 | 130 | 76.9% | 918 | 2.89% | 39 | 0.126% |
| P10 ≥ 0.9 | 110 | 65.1% | 240 | 0.76% | 59 | 0.187% |
| P10 ≥ 1 | 115 | 68.0% | 333 | 1.05% | 54 | 0.171% |

Of the tested rules that preserved every correct read here, **Mean ≥ 1** caught the most errors, 34 of 169. Raising P10 from 0.5 to 1 caught 27 additional errors at the cost of 298 additional correct reads. Adding a mean minimum of 0.5 to P10 ≥ 0.5 had no effect on the retained files.

### JPEGs whose marked PNG decoded correctly

Of 10,240 marked PNGs, 7,668 returned the expected ID. Saving each of those sources at six JPEG qualities produced 46,008 files. **120 wrong JPEG reads came from 120 sources with a verified PNG.** This subset isolates incorrect recovery after compression when the lossless read was already known to be correct.

| Minimum required | Wrong removed | % of wrong | Correct lost | % of correct | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No cutoff | 0 | 0.0% | 0 | 0.00% | 120 | 0.497% |
| Mean ≥ 0.5 | 8 | 6.7% | 0 | 0.00% | 112 | 0.464% |
| P10 ≥ 0.05 | 5 | 4.2% | 0 | 0.00% | 115 | 0.476% |
| Scheme ≥ 0.5 | 19 | 15.8% | 284 | 1.18% | 101 | 0.424% |
| **P10 ≥ 0.5** | 41 | 34.2% | 15 | 0.06% | 79 | 0.328% |
| Mean ≥ 3 | 48 | 40.0% | 43 | 0.18% | 72 | 0.299% |
| P10 ≥ 1 | 66 | 55.0% | 288 | 1.20% | 54 | 0.227% |

### P10 ≥ 0.5 by JPEG quality after a correct PNG read

All six rows use the same 7,668 sources. The cutoff caught **7 of 80** wrong IDs at qualities 50, 30 and 20 combined, compared with **34 of 40** at qualities 10 and 5. Most of its benefit in this subset came from the two most heavily compressed copies.

| JPEG quality | Wrong | Wrong removed | Wrong kept | Correct | Correct lost |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 75 | 0 | 0 | 0 | 7,601 | 3 |
| 50 | 6 | 0 | 6 | 7,419 | 1 |
| 30 | 24 | 1 | 23 | 5,928 | 1 |
| 20 | 50 | 6 | 44 | 3,043 | 5 |
| 10 | 30 | 24 | 6 | 34 | 5 |
| 5 | 10 | 10 | 0 | 0 | 0 |
| **Total** | **120** | **41** | **79** | **24,025** | **15** |

The remaining 49 wrong reads in the full experiment consisted of 12 marked PNGs and 37 JPEGs from sources whose marked PNG did not return the expected ID. All 49 came from the synthetic texture family. P10 ≥ 0.5 caught 47 of them. This explains why the pooled result looks stronger than the verified-PNG result.

### Score overlap

The percentiles below describe the variation between files. A larger value means a larger distance from the bit decision boundary at zero, as summarized by that metric. It does not establish that the recovered payload agrees with the one embedded.

| Metric and outcome | Min | P05 | Median | P95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mean · correct | 1.27508 | 5.77544 | 10.25967 | 12.64646 | 13.99355 |
| P10 · correct | 0.17393 | 1.65869 | 5.24031 | 8.49874 | 10.58274 |
| Scheme · correct | 0.00664 | 1.82460 | 7.90582 | 13.84187 | 21.15630 |
| Mean · wrong | 0.07330 | 0.28986 | 2.24813 | 6.98884 | 8.22524 |
| P10 · wrong | 0.01005 | 0.04060 | 0.44130 | 2.33123 | 3.29505 |
| Scheme · wrong | 0.00326 | 0.06050 | 1.23772 | 8.14451 | 11.34693 |

The following limits describe this sample. For each score, a minimum equal to the smallest correct score preserves all correct reads. Rejecting every observed wrong read would require a minimum **strictly above** the largest wrong score. The calculations use full precision.

| Minimum applied to | Most wrong removed with no correct loss | Least correct lost to remove all wrong | % of correct lost |
| --- | ---: | ---: | ---: |
| Mean | 47 | 6,704 | 21.10% |
| P10 | 36 | 6,791 | 21.37% |
| Scheme | 2 | 26,007 | 81.85% |

### Scheme, type and correction capacity

- **16** wrong reads used a different ECC scheme.
- **22** kept the scheme but returned a different data type.
- **131** kept both the scheme and type but returned the wrong value.

As a separate comparison, rejecting every read that used the full correction capacity would remove **167 of 169 wrong reads** and **1,449 of 31,773 correct reads** (4.56% of correct reads). The quality-50 JPEG in the integer example used all four corrections and returned the correct ID.

**The decoder can also return a wrong ID with spare capacity.** In [set 06, seed 24060788](cases.md#run-06), the PNG and the quality-75, 50 and 30 JPEGs all returned `A7323272690`. At quality 20 the decoder returned `!W322672690`. Both are ASCII6 values under `BCH_3`. The observed packet differed from the original in five protected bits, yet the decoder needed just two of three corrections to reach the wrong codeword. Its mean was 5.15239, P10 was 1.25277 and scheme minimum was 1.25339.

The only other wrong read below capacity was [set 09, seed 24090685](cases.md#run-09) at quality 5. Adobe selected `BCH_3` instead of `BCH_4` and used two of three corrections. TrustMarkID returned ASCII7 instead of UInt64.

## Where errors occurred

### By file format

| Format | Files | No detection | Incompatible | Correct | Wrong | Wrong / accepted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 10,240 | 2,510 | 50 | 7,668 | 12 | 0.156% |
| JPEG 75 | 10,240 | 2,554 | 55 | 7,620 | 11 | 0.144% |
| JPEG 50 | 10,240 | 2,722 | 58 | 7,443 | 17 | 0.228% |
| JPEG 30 | 10,240 | 4,173 | 83 | 5,954 | 30 | 0.501% |
| JPEG 20 | 10,240 | 6,990 | 142 | 3,054 | 54 | 1.737% |
| JPEG 10 | 10,240 | 9,979 | 195 | 34 | 32 | 48.485% |
| JPEG 5 | 10,240 | 9,997 | 230 | 0 | 13 | 100.000% |
| **Total** | 71,680 | 38,925 | 813 | 31,773 | 169 | 0.529% |

### By embedded ECC scheme

| Embedded scheme | Files | No detection | Incompatible | Correct | Wrong | Wrong / accepted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| BCH_SUPER | 17,920 | 9,287 | 102 | 8,529 | 2 | 0.023% |
| BCH_5 | 17,920 | 9,696 | 186 | 8,026 | 12 | 0.149% |
| BCH_4 | 17,920 | 9,882 | 193 | 7,820 | 25 | 0.319% |
| BCH_3 | 17,920 | 10,060 | 332 | 7,398 | 130 | 1.727% |
| **Total** | 71,680 | 38,925 | 813 | 31,773 | 169 | 0.529% |

Schemes carry different identifier widths and type mixtures. These counts describe those combinations. They do not measure a causal effect of changing only the scheme.

### By independent set

Both rules use a minimum of 0.5. The removed columns count wrong reads and the lost columns count correct reads. Each set contains 1,024 sources and 7,168 files.

| Set | Correct | Wrong | Sources with wrong ID | Mean removed | Mean lost | P10 removed | P10 lost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [01](cases.md#run-01) | 3,164 | 18 | 18 | 0 | 0 | 6 | 5 |
| [02](cases.md#run-02) | 3,210 | 13 | 13 | 0 | 0 | 8 | 3 |
| [03](cases.md#run-03) | 3,172 | 18 | 18 | 3 | 0 | 10 | 3 |
| [04](cases.md#run-04) | 3,174 | 20 | 20 | 2 | 0 | 14 | 1 |
| [05](cases.md#run-05) | 3,166 | 12 | 12 | 2 | 0 | 6 | 3 |
| [06](cases.md#run-06) | 3,178 | 15 | 15 | 0 | 0 | 5 | 7 |
| [07](cases.md#run-07) | 3,167 | 21 | 21 | 4 | 0 | 13 | 3 |
| [08](cases.md#run-08) | 3,177 | 21 | 21 | 1 | 0 | 11 | 2 |
| [09](cases.md#run-09) | 3,173 | 16 | 16 | 2 | 0 | 7 | 3 |
| [10](cases.md#run-10) | 3,192 | 15 | 15 | 2 | 0 | 8 | 5 |
| **Total** | 31,773 | 169 | 169 | 16 | 0 | 88 | 35 |

## Method and scope

The [experiment script](experiment.py) generated ten disjoint sets of 1,024 RGB sources with the [repository generator](../../../../../tools/generate_unmarked.py). Set `r`, numbered 1 through 10, uses consecutive seeds starting at `24,000,000 + 10,000 × r`. Every 512 × 512 source received a distinct ID. Identifier generation uses a separate deterministic random stream seeded with `24000037` and preserves the type rotation and text lengths of the smaller score study. Each set contains 256 sources per scheme, with 64 each of rings, shapes, text tables and textures. The 1,024 IDs per set comprise 256 ASCII5, 256 ASCII6, 384 ASCII7, 64 UInt36 and 64 UInt64 values.

TrustMarkID planned the payload and selected its scheme. Adobe model P embedded it once in binary mode with ECC and `WM_STRENGTH=1.5`. The experiment saved a PNG and six JPEGs independently from the same marked pixels, using 4:2:0 chroma subsampling for JPEG. All files were reopened. No JPEG was made from another JPEG. The analysis retains every attempt, including failed PNG readbacks, and reports the verified-PNG subset separately.

A read counted as correct only if the recovered scheme, full payload, type and identifier matched the embedding. All 169 wrong reads passed TrustMarkID validation and returned values different from the originals. Files without an accepted ID are classified as incompatible or undetected. The [verification script](verify.py) replayed all 71,680 packets through the pinned Adobe BCH code. It regenerated every wrong case and verified the file hash, matched type, identifier and full `tmid read --stats` record through the CLI entry point.

The seven files from one source are related observations. Counts of wrong reads and distinct sources are reported separately. The results describe this synthetic generator, identifier mix, image size, compression settings and model. They do not measure detection on unmarked images, removal, overwriting or other image transformations. No cutoff changes the CLI.

## Evidence and reproduction

- [All raw observations](runs/) contain one CSV per set and embedded scheme, including the 100 raw decisions, observed payload, file hash and decoder scores. Import identifiers and bit strings as text. Recovered identifiers use JSON escapes.
- [Outcomes](evidence/outcomes.csv), [score distributions](evidence/distributions.csv), [overlap limits](evidence/overlap.csv) and [all cutoff comparisons](evidence/cutoffs.csv) include the denominators. Outcomes, distributions and cutoffs also cover image families, data types and individual sets. Percentiles use linear interpolation at zero-based rank `(n - 1) × p`.
- [Wrong IDs](evidence/wrong.csv) include the original and observed values, PNG outcome, scheme and type, protected bit errors against the original, selector errors, correction counts and score decisions. A 1 means the wrong ID passes that rule. Download the [standalone viewer](TrustMarkID-marked-recovery.html) and open it locally to filter the cases.
- [Verification records](verification/) include per-set packet counts, CLI checks, original bit error counts and input hashes. The [Adobe revision](trustmark.json), [environment and model hashes](runs/environment.json) and [checksums](SHA256SUMS.txt) identify the inputs and outputs.

From the repository root, use Python 3.11 or newer and fresh output paths. Rebuilding the numerical tables, case catalog and viewer from the checked-in records requires only the standard library.

```console
python docs/dev/reports/synthetic_false_positives/2026-12-19-06-marked-recovery/summarize.py docs/dev/reports/synthetic_false_positives/2026-12-19-06-marked-recovery/runs docs/dev/reports/synthetic_false_positives/2026-12-19-06-marked-recovery/verification rebuilt
```

To regenerate the observations, install the [pinned project dependencies](../../../../../pyproject.toml) and match the recorded CPU environment. The experiment uses eight worker processes with one PyTorch thread each. Use `--workers 1` for a lower memory requirement. Adobe may download model weights on first use. The experiment stores observation CSVs and environment metadata, and the verifier creates temporary image files for the CLI checks. Generated images are excluded from the report.

```console
python tools/record_trustmark.py scan-revision.json docs/dev/reports/synthetic_false_positives/2026-12-19-06-marked-recovery/experiment.py measured-runs
python tools/record_trustmark.py check-revision.json docs/dev/reports/synthetic_false_positives/2026-12-19-06-marked-recovery/verify.py measured-runs measured-checks --cli
python docs/dev/reports/synthetic_false_positives/2026-12-19-06-marked-recovery/summarize.py measured-runs measured-checks measured-report
```

For a packet-only replay, pass the checked-in `runs` directory to `verify.py` and omit `--cli`. The summary requires verification records with completed CLI checks. The live check uses one PyTorch thread to match the published measurements. File hashes and floating-point scores can vary across software and hardware environments.
