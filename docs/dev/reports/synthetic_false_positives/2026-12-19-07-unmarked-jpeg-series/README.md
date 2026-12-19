# False positives on unmarked PNGs and seven JPEG qualities

19 December 2026 · TrustMarkID 0.8.0 · Model P · [Adobe commit 4c60b9fdb4](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac)

[Interactive report](TrustMarkID-unmarked-jpeg-series.html) · [Every accepted ID](accepted.md) · [All detections](evidence/detections.csv) · [Reproduction](#reproduction) · [Report index](../README.md)

**Adobe detected a watermark in 1,645 of 81,920 unmarked files (2.008%). TrustMarkID accepted 103 false IDs (0.126% of files) and rejected 1,542 detections.** All eight encodings come from one set of 10,240 distinct source images. Each source contributes one PNG and one JPEG at each quality.

Across the eight encodings, **1,529 sources (14.932%) had at least one detection and 103 (1.006%) had an accepted ID**. Each file contributes one reading. Each source counts once even when multiple encodings trigger detections.

## False positives by quality

Both rates use all files in the row as the denominator. Of the 1,645 Adobe detections, 6.26% passed TrustMarkID validation. The remaining 80,275 files produced no Adobe detection and never reached the identifier checks.

| Encoding | Files | Adobe detected | Detected % | Accepted | Accepted % | Rejected | No detection |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 10,240 | 170 | 1.660% | 10 | 0.098% | 160 | 10,070 |
| JPEG 75 | 10,240 | 208 | 2.031% | 15 | 0.146% | 193 | 10,032 |
| JPEG 50 | 10,240 | 222 | 2.168% | 15 | 0.146% | 207 | 10,018 |
| JPEG 30 | 10,240 | 214 | 2.090% | 12 | 0.117% | 202 | 10,026 |
| JPEG 20 | 10,240 | 234 | 2.285% | 16 | 0.156% | 218 | 10,006 |
| JPEG 15 | 10,240 | 205 | 2.002% | 11 | 0.107% | 194 | 10,035 |
| JPEG 10 | 10,240 | 183 | 1.787% | 17 | 0.166% | 166 | 10,057 |
| JPEG 5 | 10,240 | 209 | 2.041% | 7 | 0.068% | 202 | 10,031 |
| **All files** | **81,920** | **1,645** | **2.008%** | **103** | **0.126%** | **1,542** | **80,275** |

Adobe detections ranged from 170 on PNG to 234 on JPEG 20. False acceptances did not increase consistently as JPEG quality decreased. JPEG 10 had the most (17), and JPEG 5 had the fewest (7). The [per-encoding counts](evidence/quality.csv) describe this synthetic sample.

### Repeated detections on the same source

Of the 112 sources that triggered multiple detections, 108 triggered twice and four triggered three times. This adds 108 + 2 × 4 = 116 repeat detections. Counting each source once gives **1,645 − 116 = 1,529 distinct sources**. Of those, 1,426 had detections but no accepted ID. The two columns below count sources independently.

| Encodings per source | Sources with this many detections | Sources with this many accepted IDs |
| --- | ---: | ---: |
| 0 | 8,711 | 10,137 |
| 1 | 1,417 | 103 |
| 2 | 108 | 0 |
| 3 | 4 | 0 |

No source yielded an accepted ID in two encodings. Of the 103 sources with an accepted ID, 92 triggered only that detection. The other 11 also triggered a rejected detection in one other encoding. All 103 accepted type and value combinations were distinct.

The [source matrix](evidence/sources.csv) lists each seed and its eight outcomes. The [frequency table](evidence/source_counts.csv) includes zero counts. The [pairwise comparison](evidence/pairs.csv) counts shared detections, shared acceptances and matching typed IDs for all 28 pairs of encodings.

## ECC version bits

**An unmarked image has no embedded ECC scheme.** There is no original value against which to count selector errors. Two observable checks answer different questions.

1. **Nonzero upper bits.** Adobe’s [encoder](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L118-L145) writes `0000`, `0001`, `0010` or `0011`. A raw four-bit field in the range `0100` through `1111` is outside that set. The [decoder](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L60-L94) ignores the upper two bits and selects the ECC scheme using the lower two. TrustMarkID also allows nonzero upper bits.
2. **Selector mismatch.** TrustMarkID compares those lower two bits with `ss` in the recovered, ECC-protected `sstt` prefix. A disagreement rejects the candidate. It cannot establish which copy, if either, is correct.

The full field differs from `00ss` in **1,197 + 1,302 − 936 = 1,563 detections**. The intersection is subtracted once. Of the 1,302 selector mismatches, 852 differ in one bit and 450 differ in two. No selector mismatch passed validation.

| Encoding | Detected | Upper bits ≠ 00 | Selector ≠ ss | Both | Either | Matches 00ss | Accepted, upper ≠ 00 | Accepted, matches 00ss |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 170 | 118 | 141 | 100 | 159 | 11 | 10 | 0 |
| JPEG 75 | 208 | 145 | 154 | 103 | 196 | 12 | 11 | 4 |
| JPEG 50 | 222 | 152 | 182 | 120 | 214 | 8 | 11 | 4 |
| JPEG 30 | 214 | 152 | 168 | 120 | 200 | 14 | 11 | 1 |
| JPEG 20 | 234 | 173 | 179 | 132 | 220 | 14 | 13 | 3 |
| JPEG 15 | 205 | 158 | 165 | 124 | 199 | 6 | 10 | 1 |
| JPEG 10 | 183 | 143 | 139 | 107 | 175 | 8 | 15 | 2 |
| JPEG 5 | 209 | 156 | 174 | 130 | 200 | 9 | 5 | 2 |
| **All files** | **1,645** | **1,197** | **1,302** | **936** | **1,563** | **82** | **86** | **17** |

Requiring `00` in the upper bits would discard **86 of 103 accepted false positives (83.50%)** and leave 17 (0.0208% of all files). This is a hypothetical filter. All results use the current decoder without any additional filter. This unmarked sample cannot estimate how many genuine reads the rule would discard.

### All 16 raw version fields

| Version | Adobe scheme | Detected | Accepted | Rejected | Selector ≠ ss |
| --- | --- | ---: | ---: | ---: | ---: |
| `0000` | `BCH_SUPER` | 0 | 0 | 0 | 0 |
| `0001` | `BCH_5` | 4 | 0 | 4 | 1 |
| `0010` | `BCH_4` | 128 | 5 | 123 | 112 |
| `0011` | `BCH_3` | 316 | 12 | 304 | 253 |
| `0100` | `BCH_SUPER` | 0 | 0 | 0 | 0 |
| `0101` | `BCH_5` | 4 | 0 | 4 | 3 |
| `0110` | `BCH_4` | 128 | 15 | 113 | 106 |
| `0111` | `BCH_3` | 363 | 19 | 344 | 288 |
| `1000` | `BCH_SUPER` | 0 | 0 | 0 | 0 |
| `1001` | `BCH_5` | 10 | 1 | 9 | 6 |
| `1010` | `BCH_4` | 145 | 16 | 129 | 116 |
| `1011` | `BCH_3` | 251 | 15 | 236 | 190 |
| `1100` | `BCH_SUPER` | 0 | 0 | 0 | 0 |
| `1101` | `BCH_5` | 1 | 0 | 1 | 0 |
| `1110` | `BCH_4` | 103 | 9 | 94 | 81 |
| `1111` | `BCH_3` | 192 | 11 | 181 | 146 |

The [version counts](evidence/versions.csv) break down each raw field by encoding and protected selector. The [version checks](evidence/version_checks.csv) give the overlap and Hamming distances from `00ss` for detected, accepted and rejected files.

## Why TrustMarkID rejects a detection

The [payload decoder](../../../../../tmid/src/tmid/codec.py#L145-L176) stops at the first failed check. Each rejected file contributes to exactly one column. The selector check explains **1,302 of 1,542 rejections (84.44%)**. The remaining 240 files passed the selector check and failed a type-specific rule.

| Encoding | Selector mismatch | Integer width | ASCII5 end bit | ASCII6 padding | ASCII7 end bit | Rejected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 141 | 4 | 4 | 8 | 3 | 160 |
| JPEG 75 | 154 | 14 | 6 | 12 | 7 | 193 |
| JPEG 50 | 182 | 4 | 7 | 11 | 3 | 207 |
| JPEG 30 | 168 | 8 | 5 | 15 | 6 | 202 |
| JPEG 20 | 179 | 9 | 1 | 20 | 9 | 218 |
| JPEG 15 | 165 | 9 | 6 | 8 | 6 | 194 |
| JPEG 10 | 139 | 5 | 1 | 11 | 10 | 166 |
| JPEG 5 | 174 | 6 | 2 | 13 | 7 | 202 |
| **All files** | **1,302** | **59** | **32** | **98** | **51** | **1,542** |

The binary frame must have the expected length and contain only bits. Every detected frame passed that check. After matching `ss`, the decoder requires the following.

- Integers must have 36 or 64 value bits after the prefix.
- For ASCII5 and ASCII7, the last `1` must follow at least one complete character and lie on a character boundary. A missing or misplaced end bit fails this check.
- For ASCII6, an incomplete final group must be all zeros. The decoder strips complete trailing space groups and rejects an empty result. No file failed the empty-value check.

[Rejections by reason and candidate type](evidence/reasons.csv) includes zero counts. The [detection records](evidence/detections.csv) include the original error text and a file-specific explanation.

## Data types of accepted and rejected candidates

The two protected `tt` bits identify the candidate type. For the integer tag `01`, Adobe’s selected scheme determines the available width. A rejected payload has **no validated data type**. The rejected column shows what its tag and selected scheme would imply, even if the selector check stopped parsing before the type check.

| Tag tt | Candidate | Detected | Accepted | Rejected | Rejected on selector | Rejected after selector |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `00` | ASCII5 | 258 | 19 | 239 | 207 | 32 |
| `10` | ASCII6 | 497 | 1 | 496 | 398 | 98 |
| `11` | ASCII7 | 568 | 63 | 505 | 454 | 51 |
| `01` | UInt36 | 0 | 0 | 0 | 0 | 0 |
| `01` | UInt64 | 105 | 20 | 85 | 85 | 0 |
| `01` | Invalid 57-bit integer | 3 | 0 | 3 | 1 | 2 |
| `01` | Invalid 71-bit integer | 214 | 0 | 214 | 157 | 57 |

`BCH_SUPER` gives `UInt36` and `BCH_4` gives `UInt64`. The `BCH_5` and `BCH_3` fields leave 57 and 71 bits, respectively. Of 217 candidates with unsupported integer widths, 158 failed the selector check first and 59 reached the integer width check.

The [type counts](evidence/types.csv) split these categories by encoding. The [tag counts](evidence/tags.csv) combine all integer widths. The [ID catalog](accepted.md) and [accepted CSV](evidence/accepted.csv) give each validated type and its recovered value, including escaped control characters.

## ECC correction capacity and re-encoding differences

Adobe reports how many bit positions its BCH decoder corrected. Dividing by the selected scheme’s correction capacity gives utilization. Re-encoding the recovered binary payload under that same scheme yields a reference codeword. **Re-encoding distance** counts differing positions between this codeword and the model’s hard decisions across the 96 protected payload and ECC bits. The four version bits are excluded. No mark was embedded, so this distance measures agreement with a candidate. An original error count is undefined.

| Scheme | Used / capacity | Utilization | Distance in bits | Detected | Accepted | Rejected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `BCH_5` | 4/5 | 80% | 4 | 1 | 0 | 1 |
| `BCH_5` | 5/5 | 100% | 5 | 18 | 1 | 17 |
| `BCH_4` | 3/4 | 75% | 3 | 24 | 2 | 22 |
| `BCH_4` | 4/4 | 100% | 4 | 480 | 43 | 437 |
| `BCH_3` | 1/3 | 33.3% | 1 | 1 | 0 | 1 |
| `BCH_3` | 2/3 | 66.7% | 2 | 22 | 2 | 20 |
| `BCH_3` | 3/3 | 100% | 3 | 1,099 | 55 | 1,044 |

`BCH_SUPER` (capacity 8) produced no detections. **In all 1,645 detections, the distance equaled the reported correction count and stayed within capacity.** Of 5,428 differing positions, 4,132 were payload bits and 1,296 were ECC bits. The file-level split was 689 with changes confined to the payload, 10 confined to ECC, and 946 in both regions.

### ECC use by encoding and outcome

| Encoding | Full capacity / detected | Full / accepted | Full / rejected | Mean utilization | Mean distance in bits | Payload differences | ECC differences |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 163 / 170 | 9 / 10 | 154 / 160 | 98.68% | 3.335 | 426 | 141 |
| JPEG 75 | 200 / 208 | 14 / 15 | 186 / 193 | 98.84% | 3.274 | 511 | 170 |
| JPEG 50 | 219 / 222 | 15 / 15 | 204 / 207 | 99.62% | 3.284 | 570 | 159 |
| JPEG 30 | 210 / 214 | 12 / 12 | 198 / 202 | 99.45% | 3.313 | 545 | 164 |
| JPEG 20 | 230 / 234 | 16 / 16 | 214 / 218 | 99.47% | 3.248 | 570 | 190 |
| JPEG 15 | 199 / 205 | 10 / 11 | 189 / 194 | 99.15% | 3.332 | 514 | 169 |
| JPEG 10 | 178 / 183 | 17 / 17 | 161 / 166 | 99.27% | 3.328 | 447 | 162 |
| JPEG 5 | 198 / 209 | 6 / 7 | 192 / 202 | 98.47% | 3.301 | 549 | 141 |
| **All files** | **1,597 / 1,645** | **99 / 103** | **1,498 / 1,542** | **99.14%** | **3.300** | **4,132** | **1,296** |

**97.08% of detections and 96.12% of accepted false IDs used full correction capacity.** Rejecting all full-capacity candidates would leave 4 false IDs. The mean utilization averages individual fractions. The two rightmost columns sum bit differences across files.

The four accepted IDs with unused capacity all had nonzero upper version bits. Conversely, all 17 accepted IDs with a version field matching `00ss` used full capacity. Requiring both a matching field and unused capacity would leave **0 of 103 false IDs in this sample**. This retrospective check has no marked controls, so the cost in genuine reads is unknown.

See the [joint counts by scheme, utilization and distance](evidence/ecc.csv) and [distance breakdowns by decision](evidence/distances.csv). To inspect a case, download the [standalone HTML](TrustMarkID-unmarked-jpeg-series.html), select the encoding and click a seed. The viewer highlights the differing positions on both 96-bit strings. The CSV counts positions from zero at the first protected bit.

### An accepted integer with unused correction capacity

For [seed 25002747 at JPEG 15](accepted.md#jpeg-15), the model returned version `1010`. Adobe used `10` to choose `BCH_4`. The recovered prefix `1001` agreed on `10` and specified an integer with tag `01`. TrustMarkID therefore accepted `UInt64` value `7045403954280851207` from an unmarked image.

Re-encoding changed payload positions 24, 45 and 62, and no ECC bits. The distance was 3. Adobe reported three corrections out of a possible four. Rejecting only full-capacity reads would retain this false ID. Requiring the upper two version bits to be `00` would exclude it.

## Method and verification

The scan calls the [generator](../../../../../tools/generate_unmarked.py) for one continuous set with seeds **25,000,000 through 25,010,239**. The four families of rings, shapes, text tables and multiscale textures contribute 2,560 images each. Each image is 512 × 512 RGB. The seed identifies the same source at all eight levels. No embedding, removal or score filtering takes place.

Each PNG uses compression level 1. Each JPEG is encoded directly from the same source pixels with 4:2:0 chroma subsampling at the indicated Pillow quality. No JPEG is generated from another JPEG. The reader reopens each encoded byte stream and runs TrustMarkID with model P, binary mode and ECC enabled on the CPU. Files are generated in memory. The [observation logs](observations/) contain one row per file, including the seed, SHA-256, 100 raw decisions, three decoder score summaries and the read outcome. The eight encodings of a source are statistically dependent. These rates do not estimate prevalence in real photographs or document scans.

The audit verifies 81,920 distinct file hashes and replays every 100-bit decision through the pinned Adobe decoder and TrustMarkID. It also regenerates and rereads all **1,645 detections** in a separate process, matching their file hashes, raw bits, scores, BCH statistics and outcomes. For all **103 accepted IDs**, `tmid read --stats` also agrees on type, value, scheme and statistics. See the [verification counts](evidence/verification.csv), [Adobe revision](trustmark.json), [runtime and input hashes](observations/environment.json) and [file checksums](SHA256SUMS.txt). No generated images or model weights are included.

## Reproduction

Run these commands from the repository root in a fresh output location with the [project dependencies](../../../../../pyproject.toml) installed. The path below is relative to the repository root. The [recording utility](../../../../../tools/README.md#recording-the-installed-trustmark-revision) saves the Adobe Git revision before each model or BCH experiment. Choose new output paths for each run.

```text
python tools/record_trustmark.py scan-revision.json docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/scan.py observations
python tools/record_trustmark.py audit-revision.json docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/audit.py observations audit-out
python tools/record_trustmark.py reread-revision.json docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/reread.py observations verification.csv
python docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/summarize.py audit-out tables
```

- [scan.py](scan.py) writes eight CSV logs and the environment record. It uses four workers by default. `--workers 1` or `--workers 2` reduces memory use. Adobe may download model files to its cache on first use.
- [audit.py](audit.py) reads the logs, checks the source sequence and replays the raw bits. It writes `detections.csv` and `sources.csv`. It uses the [rejection classifier](../2026-12-19-04-detection-audit/replay.py) from report 04. Keep both directories in the repository.
- [reread.py](reread.py) regenerates the detections, writes accepted cases to a temporary file for the CLI check and saves `verification.csv`. The temporary directory is removed on exit.
- [summarize.py](summarize.py) uses the Python standard library and the local HTML file as a template. It builds the aggregate CSV tables, ID catalog and offline viewer. The published `evidence/` directory also includes the two audit files and the verification counts.

To rebuild only the tables, catalog and viewer from the committed evidence, run the following command. No model download is needed.

```text
python docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/summarize.py docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/evidence tables
```

Read bit strings as text to retain leading zeros. The `identifier_json` column stores a JSON string, even for an integer ID. The `matched_type` field is populated only when validation succeeds.
