# False positives with corrected Adobe BCH decoding

19 December 2026 · TrustMarkID 0.8.0 · Model P · [Adobe commit 4c60b9fdb4](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac)

[All 428 detections](cases.md) · [Searchable HTML](TrustMarkID-detection-audit.html) · [Accepted IDs](#all-31-accepted-identifiers) · [Rejection checks](#why-trustmarkid-rejected-397-detections) · [Report index](../README.md)

**Adobe detected a watermark in 428 of 20,480 unmarked files. TrustMarkID accepted 31 of those detections and rejected 397.** The files represent 10,240 independent sources. Six sources were detected in both formats, yielding 428 - 6 = 422 distinct images. TrustMarkID accepted an ID for 31 distinct images. Every accepted ID is a false positive.

## Files and sources

| Counting unit | Examined | Adobe detected | Detection rate | TrustMarkID accepted | Acceptance rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| PNG files | 10,240 | 208 | 2.031% | 11 | 0.107% |
| JPEG files | 10,240 | 220 | 2.148% | 20 | 0.195% |
| **All files** | **20,480** | **428** | **2.090%** | **31** | **0.151%** |
| **Distinct sources, either format** | **10,240** | **422** | **4.121%** | **31** | **0.303%** |

Each run contributes 1,024 unmarked sources, each saved as a PNG and a quality-75 JPEG. The two encodings of each source are paired observations. Among the 428 Adobe detections, 31/428 (7.24%) passed TrustMarkID validation.

| PNG outcome | JPEG undetected | JPEG rejected | JPEG accepted | All sources |
| --- | ---: | ---: | ---: | ---: |
| Undetected | 9,818 | 195 | 19 | 10,032 |
| Rejected | 191 | 5 | 1 | 197 |
| Accepted | 11 | 0 | 0 | 11 |
| **Total** | **10,020** | **200** | **20** | **10,240** |

Adobe detected only the PNG for 202 sources, only the JPEG for 214 and both for six. Five of those six failed the protected selector check in both formats. [Run 07, source 0165](cases.md#run-07) failed that check in PNG and yielded an accepted ASCII7 value in JPEG. No source produced two accepted results. Of the 422 detected sources, 391 had no accepted result in either format.

## Re-encoding differences and correction capacity

For each detection, Adobe’s binary encoder regenerates a codeword from the full recovered payload under the detected scheme. **Re-encoding distance** counts positions where those bits differ from the archived model decisions. The comparison includes the prefix and all other payload and ECC bits at positions 0 through 95. It excludes the four unprotected version bits. **Correction capacity** is the maximum number of bit errors the scheme is designed to correct. **Reported corrections** count the error locations returned by Adobe.

| ECC scheme | Distance (bits) | Reported corrections | Capacity (bits) | Capacity used | Detected | Rejected | Accepted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `BCH_5` | 4 | 4 | 5 | 80% | 1 | 1 | 0 |
| `BCH_5` | 5 | 5 | 5 | 100% | 3 | 3 | 0 |
| `BCH_4` | 3 | 3 | 4 | 75% | 7 | 5 | 2 |
| `BCH_4` | 4 | 4 | 4 | 100% | 133 | 118 | 15 |
| `BCH_3` | 2 | 2 | 3 | 66.7% | 4 | 4 | 0 |
| `BCH_3` | 3 | 3 | 3 | 100% | 280 | 266 | 14 |
| **Total** | | | | | **428** | **397** | **31** |

`BCH_SUPER` has capacity 8 and produced no detections. In all 428 detections the distance equaled the reported correction count and stayed within capacity. Of 1,420 differing positions, 1,076 were payload bits and 344 were ECC bits. The [case tables](cases.md) give the two counts and exact positions for every file.

**416/428 detections (97.20%) and 29/31 accepted IDs (93.55%) used the full correction capacity.** The two accepted exceptions were `02/0238.png` and `04/0762.jpg`. Both were ASCII7 under `BCH_4` with distance 3 and capacity 4. A rule discarding every full-capacity result would still retain both false IDs. These unmarked controls cannot measure how many genuine marks such a rule would discard. No original embedded codeword exists here. Distance measures consistency with the recovered candidate.

## Why TrustMarkID rejected 397 detections

The [parser](https://github.com/pchemguy/TrustMarkID/blob/6177e81ce8cdd00c610a1b33e30fd9c9f78708f1/tmid/src/tmid/codec.py#L145-L176) stops at the first failing check. Each rejection contributes once. The [rejected file list](evidence/rejected.csv) includes the exact exception and the values that triggered it.

| First failed check | PNG | JPEG | Total | What the parser found |
| --- | ---: | ---: | ---: | --- |
| Binary payload and length | 0 | 0 | 0 | Every detection had the correct binary length for its scheme. |
| Protected scheme selector | 174 | 172 | **346** | Protected `ss` disagreed with the two effective version bits in one position for 240 files and both positions for 106. |
| Integer width | 6 | 6 | **12** | `tt=01` under `BCH_3` leaves 71 value bits. The supported integer widths are 36 and 64. |
| ASCII5 end bit | 2 | 4 | **6** | The rightmost `1` did not follow a whole number of 5-bit characters. |
| ASCII6 partial group | 9 | 10 | **19** | The incomplete trailing group contained at least one `1`. All leftover bits must be zero. |
| ASCII6 empty value | 0 | 0 | 0 | No value became empty after stripping trailing space groups. |
| ASCII7 end bit | 6 | 8 | **14** | The rightmost `1` did not follow a whole number of 7-bit characters. |
| **Total** | **197** | **200** | **397** | |

The protected selector rejected 346/397 (87.15%) of the incompatible candidates. Of the 82 candidates that passed it, 51 failed a type-specific check and 31 passed. ASCII5 and ASCII7 share one parser error. The table separates them by their declared type bits. All 20 had a misaligned end bit. A selector mismatch ends parsing before a type can be matched.

## Matched data types

| Matched type | PNG | JPEG | `BCH_SUPER` | `BCH_5` | `BCH_4` | `BCH_3` | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| UInt36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UInt64 | 1 | 3 | 0 | 0 | 4 | 0 | **4** |
| ASCII5 | 1 | 4 | 0 | 0 | 0 | 5 | **5** |
| ASCII6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASCII7 | 9 | 13 | 0 | 0 | 13 | 9 | **22** |
| **Total** | **11** | **20** | **0** | **0** | **17** | **14** | **31** |

## All 31 accepted identifiers

The matched type comes directly from the decoded `Identifier.kind`, including the scheme-dependent integer width. Values use JSON string escaping to preserve control characters, leading spaces, backslashes and all UInt64 digits. The last two columns show how many payload and ECC bits differed and how the total distance compares with the scheme’s correction capacity.

| Run | File | Scheme | `sstt` | Type | Identifier as JSON | Payload + ECC | Distance / capacity |
| ---: | --- | --- | --- | --- | --- | ---: | ---: |
| 01 | 0023.png | `BCH_4` | `1001` | **UInt64** | <code>"12521959937343546784"</code> | 4 + 0 | 4 / 4 |
| 01 | 0988.png | `BCH_3` | `1111` | **ASCII7** | <code>"A&#92;u0006m&#92;u0018qA&#92;u0017&#96;F."</code> | 3 + 0 | 3 / 3 |
| 02 | 0238.png | `BCH_4` | `1011` | **ASCII7** | <code>"DBb&#92;u001cQI&#92;u0019&#96;&#92;u0014"</code> | 1 + 2 | 3 / 4 |
| 02 | 0475.jpg | `BCH_4` | `1001` | **UInt64** | <code>"17311177184714973330"</code> | 2 + 2 | 4 / 4 |
| 02 | 0905.png | `BCH_3` | `1111` | **ASCII7** | <code>"#&#92;u000f&#92;u0016&#92;u0016i&#92;u0005&#92;u0013&#96;FV"</code> | 2 + 1 | 3 / 3 |
| 03 | 0814.jpg | `BCH_4` | `1011` | **ASCII7** | <code>"IVC4h2&#92;u0010j&lt;"</code> | 3 + 1 | 4 / 4 |
| 04 | 0040.jpg | `BCH_3` | `1111` | **ASCII7** | <code>"CW4&#92;u0004h&#92;u0005&#92;u0014hVH"</code> | 2 + 1 | 3 / 3 |
| 04 | 0087.png | `BCH_4` | `1011` | **ASCII7** | <code>"8+HL1E9MV"</code> | 2 + 2 | 4 / 4 |
| 04 | 0420.jpg | `BCH_3` | `1100` | **ASCII5** | <code>"RVOAGSFPYSB]HH"</code> | 1 + 2 | 3 / 3 |
| 04 | 0762.jpg | `BCH_4` | `1011` | **ASCII7** | <code>"+&#92;u0006&#92;u001e&#92;&#92;(&#92;u001ds&#92;u0010M"</code> | 2 + 1 | 3 / 4 |
| 05 | 0097.jpg | `BCH_4` | `1001` | **UInt64** | <code>"9672802835641311252"</code> | 2 + 2 | 4 / 4 |
| 05 | 0148.jpg | `BCH_3` | `1100` | **ASCII5** | <code>"QV]KKUHUHWNMBN"</code> | 2 + 1 | 3 / 3 |
| 05 | 0535.jpg | `BCH_4` | `1011` | **ASCII7** | <code>" X[R3&#92;u0012!CM"</code> | 3 + 1 | 4 / 4 |
| 05 | 0746.png | `BCH_4` | `1011` | **ASCII7** | <code>"LUwVy4&#92;u0001#M"</code> | 2 + 2 | 4 / 4 |
| 05 | 0755.jpg | `BCH_4` | `1001` | **UInt64** | <code>"15304407935976248195"</code> | 2 + 2 | 4 / 4 |
| 05 | 0814.jpg | `BCH_3` | `1111` | **ASCII7** | <code>"&#92;n&#92;u0004&#92;u001d&#92;u0006/&#92;u00013 M_"</code> | 3 + 0 | 3 / 3 |
| 06 | 0091.jpg | `BCH_4` | `1011` | **ASCII7** | <code>"YG4Td&#92;&#92;!bR"</code> | 3 + 1 | 4 / 4 |
| 07 | 0106.png | `BCH_4` | `1011` | **ASCII7** | <code>"mV~FzBr9&#92;u007f"</code> | 2 + 2 | 4 / 4 |
| 07 | 0165.jpg | `BCH_3` | `1111` | **ASCII7** | <code>"I&#92;u0019$V&#92;&#92;&#92;u0014&#96;&#92;"9."</code> | 3 + 0 | 3 / 3 |
| 07 | 0523.jpg | `BCH_3` | `1100` | **ASCII5** | <code>"XTZN&#92;&#92;O]HUG&#92;&#92;MLM"</code> | 2 + 1 | 3 / 3 |
| 07 | 0696.png | `BCH_3` | `1111` | **ASCII7** | <code>";RL&#92;u0005C&#92;u00113g&#92;u001b_"</code> | 3 + 0 | 3 / 3 |
| 08 | 0123.jpg | `BCH_3` | `1111` | **ASCII7** | <code>"U&#92;u001b&#92;u0004^&#92;u0000[3K5&#92;u0002"</code> | 3 + 0 | 3 / 3 |
| 08 | 0894.png | `BCH_4` | `1011` | **ASCII7** | <code>"A&#92;u001c$&#92;u0018h&#92;byX~"</code> | 3 + 1 | 4 / 4 |
| 08 | 1005.jpg | `BCH_4` | `1011` | **ASCII7** | <code>"&#92;u000e&#92;u0007lHk&#92;u000b-AI"</code> | 3 + 1 | 4 / 4 |
| 09 | 0142.png | `BCH_4` | `1011` | **ASCII7** | <code>"&#92;b&#92;u0017~J%E&#92;u0001&#92;u0012]"</code> | 3 + 1 | 4 / 4 |
| 09 | 0680.jpg | `BCH_3` | `1100` | **ASCII5** | <code>"[_&#92;&#92;SCCHD@MH@&#92;&#92;J"</code> | 3 + 0 | 3 / 3 |
| 09 | 0817.jpg | `BCH_3` | `1111` | **ASCII7** | <code>"k&#92;nD*p&#92;u000bbEsE"</code> | 3 + 0 | 3 / 3 |
| 10 | 0491.png | `BCH_3` | `1100` | **ASCII5** | <code>"PE]FHSSP@[VXKN"</code> | 1 + 2 | 3 / 3 |
| 10 | 0798.jpg | `BCH_4` | `1011` | **ASCII7** | <code>"H&#92;u0017O_!9= &#92;u001a"</code> | 3 + 1 | 4 / 4 |
| 10 | 0959.jpg | `BCH_3` | `1111` | **ASCII7** | <code>"Y&#92;&#92;&#92;u000f8_pUtN&#92;u000e"</code> | 3 + 0 | 3 / 3 |
| 10 | 1009.jpg | `BCH_4` | `1011` | **ASCII7** | <code>"s&#92;u0013&#92;u0004N1&#92;ta&amp;&#92;u0015"</code> | 2 + 2 | 4 / 4 |

## Independent runs

Each row covers 1,024 PNG and 1,024 JPEG files. Open a run to see its detections. No fixed-seed repetitions are included.

| Run | PNG detected | JPEG detected | Files detected | Sources detected | Files rejected | PNG accepted | JPEG accepted | Files accepted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Run 01](cases.md#run-01) | 23 | 19 | 42 | 42 | 40 | 2 | 0 | 2 |
| [Run 02](cases.md#run-02) | 30 | 15 | 45 | 44 | 42 | 2 | 1 | 3 |
| [Run 03](cases.md#run-03) | 14 | 16 | 30 | 30 | 29 | 0 | 1 | 1 |
| [Run 04](cases.md#run-04) | 14 | 22 | 36 | 35 | 32 | 1 | 3 | 4 |
| [Run 05](cases.md#run-05) | 18 | 27 | 45 | 45 | 39 | 1 | 5 | 6 |
| [Run 06](cases.md#run-06) | 11 | 26 | 37 | 37 | 36 | 0 | 1 | 1 |
| [Run 07](cases.md#run-07) | 27 | 32 | 59 | 57 | 55 | 2 | 2 | 4 |
| [Run 08](cases.md#run-08) | 19 | 25 | 44 | 44 | 41 | 1 | 2 | 3 |
| [Run 09](cases.md#run-09) | 22 | 15 | 37 | 36 | 34 | 1 | 2 | 3 |
| [Run 10](cases.md#run-10) | 30 | 23 | 53 | 52 | 49 | 1 | 3 | 4 |
| **Total** | **208** | **220** | **428** | **422** | **397** | **11** | **20** | **31** |

## Evidence and reproduction

Download the [standalone HTML report](TrustMarkID-detection-audit.html) and open it locally to filter the detections and highlight each differing bit. The [Markdown tables](cases.md) work directly on GitHub. CSV files preserve the measurements for analysis.

| File | Contents |
| --- | --- |
| [detections.csv](evidence/detections.csv) | 428 detections with the observed and regenerated 96-bit strings, differing positions, payload, version bits, selector, type bits, correction count, limit, utilization and outcome. |
| [accepted.csv](evidence/accepted.csv) | 31 accepted cases with matched types and escaped values. |
| [rejected.csv](evidence/rejected.csv) | 397 rejected cases with the first parser error and a diagnostic for that packet. |
| [sources.csv](evidence/sources.csv) | 10,240 rows keyed by seed. Each format column contains `not-detected`, `rejected` or the matched type. |
| [runs.csv](evidence/runs.csv) | File and source totals by run. |
| [trustmark.json](trustmark.json) | Resolved Adobe Git revision recorded before replay. |
| [SHA256SUMS.txt](SHA256SUMS.txt) | Integrity checks for the report, code and evidence files. |

The [replay script](replay.py) checks the [run inventory](../2026-12-19-02-independent-seeds/runs/checks.csv), all ten reading-log hashes and all source pairs. It uses only file identity and the archived 100 hard decisions from each model P inference. It passes every observation to the corrected Adobe binary decoder, reads its error locations and regenerates the codeword independently. It verifies the distance against TrustMarkID’s measurement function and the type or first rejection against the inspection classifier. No previous detection flag, recovered value or correction count contributes to the results.

This is a decoder replay of the recorded images. It neither regenerates images nor runs model inference again. Rates apply to the synthetic inputs and these model decisions.

Use Python 3.11 or newer, Git and a clean installation from this repository with the [pinned Adobe dependency](../../../../../pyproject.toml). From the repository root, choose a new JSON filename and a new directory.

```console
python -m pip install .
python tools/record_trustmark.py audit-revision.json docs/dev/reports/synthetic_false_positives/2026-12-19-04-detection-audit/replay.py audit-output
```

The recorder saves the installed revision before the replay. The script reads the archived packet logs and writes five CSV files to `audit-output`. No images or weights are downloaded during the replay. Compare the CSV files with [the committed evidence](evidence/). When importing CSV files, treat all bit strings, positions and escaped identifiers as text.
