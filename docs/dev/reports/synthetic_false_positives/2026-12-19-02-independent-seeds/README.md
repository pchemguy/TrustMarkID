# False positives across independent synthetic image sets

19 December 2026 · TrustMarkID 0.7.0 · Adobe TrustMark 0.9.2 · Model P

[Report index](../README.md) · [Searchable HTML](TrustMarkID-independent-seeds.html) · [All detected payloads](audit/payloads.csv) · [All accepted IDs](audit/accepted.csv) · [Run statistics](runs/summary.csv)

**Adobe returned 513 payloads from 20,480 unmarked files (2.50%). TrustMarkID accepted 35 false identifiers (0.17%) and rejected 478 candidates.** Each run generated 1,024 new sources from a disjoint seed range. Each source produced a PNG and a quality-75 JPEG. No image was watermarked or passed through removal.

| Format | Files | Adobe detected | Rejected | TrustMarkID accepted |
| --- | ---: | ---: | ---: | ---: |
| PNG | 10,240 | 251 (2.451%) | 238 | 13 (0.127%) |
| JPEG | 10,240 | 262 (2.559%) | 240 | 22 (0.215%) |
| Total | 20,480 | 513 (2.505%) | 478 | 35 (0.171%) |

Across 10 disjoint runs of 2,048 files, Adobe detections ranged from 37 to 64 (mean 51.3, sample SD 7.97). Acceptances ranged from 2 to 6 (mean 3.5, sample SD 1.27). The [fixed-seed experiment](../2026-12-19-01-fixed-seed/README.md) used a separate set of images. Its measurements are excluded from these rates.

## Per-run measurements

Select a run number for its generation log, raw readings and complete table of candidate payloads. The HTML report supports filtering by run, decision, format and ECC scheme. Download it and open it locally.

| Run | Base seed | PNG detected | PNG accepted | JPEG detected | JPEG accepted | Detected | Rejected | Accepted | Time (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [01](runs/run-01/README.md) | 21010000 | 28 | 3 | 24 | 0 | 52 | 49 | 3 | 66.6 |
| [02](runs/run-02/README.md) | 21020000 | 34 | 2 | 20 | 1 | 54 | 51 | 3 | 70.0 |
| [03](runs/run-03/README.md) | 21030000 | 15 | 0 | 22 | 2 | 37 | 35 | 2 | 70.2 |
| [04](runs/run-04/README.md) | 21040000 | 22 | 1 | 27 | 3 | 49 | 45 | 4 | 68.8 |
| [05](runs/run-05/README.md) | 21050000 | 24 | 1 | 35 | 5 | 59 | 53 | 6 | 69.5 |
| [06](runs/run-06/README.md) | 21060000 | 18 | 1 | 32 | 1 | 50 | 48 | 2 | 71.2 |
| [07](runs/run-07/README.md) | 21070000 | 30 | 2 | 34 | 3 | 64 | 59 | 5 | 73.3 |
| [08](runs/run-08/README.md) | 21080000 | 20 | 1 | 27 | 2 | 47 | 44 | 3 | 75.1 |
| [09](runs/run-09/README.md) | 21090000 | 27 | 1 | 16 | 2 | 43 | 40 | 3 | 71.7 |
| [10](runs/run-10/README.md) | 21100000 | 33 | 1 | 25 | 3 | 58 | 54 | 4 | 73.7 |
| **Total** | — | 251 | 13 | 262 | 22 | 513 | 478 | 35 | 710.2 |

The loop took 11 min 50.2 s. Timings include generation, hashing and decoding. They exclude the separate audit and CLI checks. Sample SD measures how much the counts varied across the ten runs.

## Accepted identifiers

All 35 accepted IDs were distinct. They comprised 6 ASCII5 strings, 25 ASCII7 strings and 4 UInt64 integers. The mean absolute logit ranged from 0.027096 to 0.321652. All 35 accepted files were read again through the CLI entry point with a fresh model for each call. Every ID, type, ECC scheme and all six statistics matched. These verification reads are excluded from the totals.

The `\xHH` notation represents one byte in hexadecimal. ECC used shows the reported correction count and the scheme limit. Distance counts the differences between the raw and re-encoded packets over the 96 protected bits.

| Run/file | Type | Identifier | Scheme | Mean absolute logit | ECC used | Distance |
| --- | --- | --- | --- | ---: | ---: | ---: |
| [01/0023.png](runs/run-01/README.md) | UInt64 | <code>12521959937343546784</code> | BCH_4 | 0.122389 | 4/4 | 4 |
| [01/0681.png](runs/run-01/README.md) | ASCII7 | <code>c&#92;x0EG&#92;x00)&#92;x01r&#96;&#92;x06&lt;</code> | BCH_3 | 0.051313 | 3/3 | 14 |
| [01/0988.png](runs/run-01/README.md) | ASCII7 | <code>A&#92;x06m&#92;x18qA&#92;x17&#96;F.</code> | BCH_3 | 0.077978 | 3/3 | 3 |
| [02/0238.png](runs/run-02/README.md) | ASCII7 | <code>DBb&#92;x1CQI&#92;x19&#96;&#92;x14</code> | BCH_4 | 0.043124 | 3/4 | 3 |
| [02/0475.jpg](runs/run-02/README.md) | UInt64 | <code>17311177184714973330</code> | BCH_4 | 0.038264 | 4/4 | 4 |
| [02/0905.png](runs/run-02/README.md) | ASCII7 | <code>#&#92;x0F&#92;x16&#92;x16i&#92;x05&#92;x13&#96;FV</code> | BCH_3 | 0.036015 | 3/3 | 3 |
| [03/0769.jpg](runs/run-03/README.md) | ASCII7 | <code>M&#92;x12N&#93;z&#92;x129pWx</code> | BCH_3 | 0.060256 | 0/3 | 11 |
| [03/0814.jpg](runs/run-03/README.md) | ASCII7 | <code>IVC4h2&#92;x10j&lt;</code> | BCH_4 | 0.083578 | 4/4 | 4 |
| [04/0040.jpg](runs/run-04/README.md) | ASCII7 | <code>CW4&#92;x04h&#92;x05&#92;x14hVH</code> | BCH_3 | 0.065180 | 3/3 | 3 |
| [04/0087.png](runs/run-04/README.md) | ASCII7 | <code>8+HL1E9MV</code> | BCH_4 | 0.093391 | 4/4 | 4 |
| [04/0420.jpg](runs/run-04/README.md) | ASCII5 | <code>RVOAGSFPYSB&#93;HH</code> | BCH_3 | 0.084040 | 3/3 | 3 |
| [04/0762.jpg](runs/run-04/README.md) | ASCII7 | <code>&#92;x2B&#92;x06&#92;x1E&#92;x5C(&#92;x1Ds&#92;x10M</code> | BCH_4 | 0.067113 | 3/4 | 3 |
| [05/0097.jpg](runs/run-05/README.md) | UInt64 | <code>9672802835641311252</code> | BCH_4 | 0.046410 | 4/4 | 4 |
| [05/0148.jpg](runs/run-05/README.md) | ASCII5 | <code>QV&#93;KKUHUHWNMBN</code> | BCH_3 | 0.119098 | 3/3 | 3 |
| [05/0535.jpg](runs/run-05/README.md) | ASCII7 | <code>&#92;x20X&#91;R3&#92;x12!CM</code> | BCH_4 | 0.170574 | 4/4 | 4 |
| [05/0746.png](runs/run-05/README.md) | ASCII7 | <code>LUwVy4&#92;x01#M</code> | BCH_4 | 0.059070 | 4/4 | 4 |
| [05/0755.jpg](runs/run-05/README.md) | UInt64 | <code>15304407935976248195</code> | BCH_4 | 0.321652 | 4/4 | 4 |
| [05/0814.jpg](runs/run-05/README.md) | ASCII7 | <code>&#92;x0A&#92;x04&#92;x1D&#92;x06/&#92;x013&#92;x20M&#95;</code> | BCH_3 | 0.244601 | 3/3 | 3 |
| [06/0091.jpg](runs/run-06/README.md) | ASCII7 | <code>YG4Td&#92;x5C!bR</code> | BCH_4 | 0.036082 | 4/4 | 4 |
| [06/0428.png](runs/run-06/README.md) | ASCII7 | <code>Awt^yE1&#96;^p</code> | BCH_3 | 0.058652 | 0/3 | 8 |
| [07/0106.png](runs/run-07/README.md) | ASCII7 | <code>mV~FzBr9&#92;x7F</code> | BCH_4 | 0.062817 | 4/4 | 4 |
| [07/0132.jpg](runs/run-07/README.md) | ASCII5 | <code>A&#92;x5CYWXCRQ&#91;OIOXM</code> | BCH_3 | 0.092876 | 0/3 | 13 |
| [07/0165.jpg](runs/run-07/README.md) | ASCII7 | <code>I&#92;x19$V&#92;x5C&#92;x14&#96;&quot;9.</code> | BCH_3 | 0.036282 | 3/3 | 3 |
| [07/0523.jpg](runs/run-07/README.md) | ASCII5 | <code>XTZN&#92;x5CO&#93;HUG&#92;x5CMLM</code> | BCH_3 | 0.174353 | 3/3 | 3 |
| [07/0696.png](runs/run-07/README.md) | ASCII7 | <code>;RL&#92;x05C&#92;x113g&#92;x1B&#95;</code> | BCH_3 | 0.062338 | 3/3 | 3 |
| [08/0123.jpg](runs/run-08/README.md) | ASCII7 | <code>U&#92;x1B&#92;x04^&#92;x00&#91;3K5&#92;x02</code> | BCH_3 | 0.057186 | 3/3 | 3 |
| [08/0894.png](runs/run-08/README.md) | ASCII7 | <code>A&#92;x1C$&#92;x18h&#92;x08yX~</code> | BCH_4 | 0.027096 | 4/4 | 4 |
| [08/1005.jpg](runs/run-08/README.md) | ASCII7 | <code>&#92;x0E&#92;x07lHk&#92;x0B-AI</code> | BCH_4 | 0.274352 | 4/4 | 4 |
| [09/0142.png](runs/run-09/README.md) | ASCII7 | <code>&#92;x08&#92;x17~J%E&#92;x01&#92;x12&#93;</code> | BCH_4 | 0.081359 | 4/4 | 4 |
| [09/0680.jpg](runs/run-09/README.md) | ASCII5 | <code>&#91;&#95;&#92;x5CSCCHD@MH@&#92;x5CJ</code> | BCH_3 | 0.101453 | 3/3 | 3 |
| [09/0817.jpg](runs/run-09/README.md) | ASCII7 | <code>k&#92;x0AD&#42;p&#92;x0BbEsE</code> | BCH_3 | 0.073933 | 3/3 | 3 |
| [10/0491.png](runs/run-10/README.md) | ASCII5 | <code>PE&#93;FHSSP@&#91;VXKN</code> | BCH_3 | 0.043288 | 3/3 | 3 |
| [10/0798.jpg](runs/run-10/README.md) | ASCII7 | <code>H&#92;x17O&#95;!9=&#92;x20&#92;x1A</code> | BCH_4 | 0.055142 | 4/4 | 4 |
| [10/0959.jpg](runs/run-10/README.md) | ASCII7 | <code>Y&#92;x5C&#92;x0F8&#95;pUtN&#92;x0E</code> | BCH_3 | 0.106041 | 3/3 | 3 |
| [10/1009.jpg](runs/run-10/README.md) | ASCII7 | <code>s&#92;x13&#92;x04N1&#92;x09a&amp;&#92;x15</code> | BCH_4 | 0.041667 | 4/4 | 4 |

**The decoder reported zero corrections for three false IDs.** Two more used 3/4 of the correction capacity. The other 30 used the full capacity. A low correction count alone cannot establish that an image was marked.

The reported BCH count differed from the re-encoding distance for 85 of the 513 detections. The following four accepted IDs had distances above the scheme limit. All four used BCH_3.

| Run | File | Type | ECC used | Distance over 96 bits |
| ---: | --- | --- | ---: | ---: |
| 01 | `0681.png` | ASCII7 | 3/3 | 14 |
| 03 | `0769.jpg` | ASCII7 | 0/3 | 11 |
| 06 | `0428.png` | ASCII7 | 0/3 | 8 |
| 07 | `0132.jpg` | ASCII5 | 0/3 | 13 |

For the other 31 accepted files, the distance equaled the reported correction count and fell within the scheme limit. Their payloads were still false positives. Since these sources were never marked, there is no original watermark against which to measure corruption.

## All detected payloads

The [payload catalog](audit/payloads.csv) contains 513 detections with 513 distinct payload bit strings. None occurred in the fixed controls. A row is identified by run number and filename. The source seed also links the PNG and JPEG observations. The raw and re-encoded field names end in `_100_bits`. The `payload_bits` field contains the corrected payload with its four-bit `sstt` prefix, value, terminator where required and padding. Its first two bits must agree with the final two version bits. See the [payload specification](../../../spec/PAYLOAD.md#framing).

| TrustMarkID decision | PNG | JPEG | Total |
| --- | ---: | ---: | ---: |
| Scheme selector mismatch | 213 | 210 | 423 |
| Accepted false ID | 13 | 22 | 35 |
| Invalid text terminator | 8 | 13 | 21 |
| Nonzero ASCII6 padding | 10 | 11 | 21 |
| Invalid integer width | 7 | 6 | 13 |

The full ECC column counts detections at 100% utilization. The last column counts discrepancies between the reported correction count and protected distance.

| Scheme | Detected | Rejected | Accepted | Full ECC | Count differs from distance |
| --- | ---: | ---: | ---: | ---: | ---: |
| BCH_SUPER | 0 | 0 | 0 | 0 | 0 |
| BCH_5 | 4 | 4 | 0 | 3 | 0 |
| BCH_4 | 167 | 150 | 17 | 157 | 27 |
| BCH_3 | 342 | 324 | 18 | 318 | 58 |

Import bit strings, version fields and identifiers as text. Spreadsheet software can round integers and remove leading zeros. The `identifier_json` column preserves the original string, including control characters. The display column escapes spaces, nonprintable bytes, backslashes and leading spreadsheet formula markers. Each run's `readings.jsonl` is the complete record for all files, including negative reads.

## Source pairs and image families

At least one format triggered Adobe detection for 503/10,240 (4.91%) sources. TrustMarkID accepted an ID for 35/10,240 (0.34%) sources. Count each PNG and JPEG pair once for this comparison.

| Outcome | PNG only | JPEG only | Both | Either | Neither |
| --- | ---: | ---: | ---: | ---: | ---: |
| Detected | 241 | 252 | 10 | 503 | 9,737 |
| Accepted | 13 | 22 | 0 | 35 | 10,205 |

Each family contributed 2,560 source images, each in two formats. The family table uses files as the denominator.

| Family | Files | Adobe detected | TrustMarkID accepted |
| --- | ---: | ---: | ---: |
| Rings | 5,120 | 163 (3.18%) | 8 (0.16%) |
| Shapes | 5,120 | 82 (1.60%) | 8 (0.16%) |
| Text | 5,120 | 122 (2.38%) | 9 (0.18%) |
| Texture | 5,120 | 146 (2.85%) | 10 (0.20%) |

These rates describe this synthetic generator, the balanced mix of four families, these two encodings and the recorded software stack. They do not establish a false-positive rate for photographs, scans or other model versions.

## Measurement and verification

[Environment and model hashes](runs/environment.json) · [Run timings and log hashes](runs/checks.csv) · [Script output](loop.log) · [Audit output](audit.log) · [CLI verification](cli.jsonl) · [Checksums](SHA256SUMS.txt)

The experiment uses [TrustMarkID at 35e9f2c](https://github.com/pchemguy/TrustMarkID/tree/35e9f2c62754f81ae0565425e38adaa18e2a9ebe). The base for run `r` is `21010000 + (r - 1) * 10000`. The effective seed is the base plus the local source index from 0 through 1023. The generator receives the base in each worker process. Its drawing order, bundled font, encoders, 512 by 512 RGB dimensions and quality-75 JPEG with 4:2:0 subsampling are unchanged. PNG and JPEG both come directly from the same RGB image. Four workers generate disjoint groups of 256 sources. The loop rejects any duplicate encoded file or decoded RGB hash across these runs and the fixed-seed reference. It does not select or replace cases based on decoder results.

After generation, four freshly spawned processes each load a new model P with binary mode and ECC enabled. They decode 512 images individually using the [same scanner](../2026-12-19-01-fixed-seed/tools/repeat_unmarked.py) as the fixed experiment. Each worker uses two CPU threads. Each log records SHA-256 fingerprints of the file bytes, decoded RGB pixels and 100 float32 model scores in little-endian order. The raw packet thresholds each score at zero. The audit rehashed all 20,480 separate files on disk and verified 10,240 distinct seeds and 20,480 distinct pixel hashes. No seeds, files or decoded images overlapped with the fixed controls.

| Statistic | Meaning |
| --- | --- |
| `mean_abs_logit` | Mean of the absolute values of all 100 decoder scores. A logit is the raw model score for one bit before thresholding. |
| `p10_abs_logit` | Inclusive 10th percentile of those absolute scores. |
| `schema_min_abs_logit` | Smaller absolute score of the two version bits used for scheme selection. |
| `corrected_bits` | Number of BCH error locations reported by the decoder. |
| `correction_capacity` | Maximum correctable errors for the selected scheme. |
| `ecc_utilization` | Reported correction count divided by capacity. |

The last three are null for negative reads. The [per-scheme counts](audit/schemes.csv) and [decision breakdown](audit/decisions.csv) cover detections. [Format](audit/formats.csv) and [family](audit/families.csv) counts cover all files. [Pair counts](audit/source_pairs.csv) use source images. [Totals](audit/totals.json) include the number of distinct typed IDs and protected-distance discrepancies.

## Reproduce the results

Run the commands below from this report directory. Keep both report directories and their relative layout. The scripts share the fixed-seed scanner and catalog functions. The audit verifies the exact bytes of the loop script and shared reader against their recorded SHA-256 hashes. Generated images, Python packages and model checkpoints are excluded from Git.

### Audit the saved logs offline

[audit_independent.py](tools/audit_independent.py) uses Python 3.12 and its standard library. It checks the inventories and hashes, seed separation, pairing, packet lengths, scheme selection, distances and counts. It writes the eight audit files into the chosen directory and replaces files with those names there. Choose a new directory to preserve saved results.

```console
python -I tools/audit_independent.py runs --out audit-check
```

Compare the outputs with [audit/](audit/). The audit fails on inconsistent records. Use `--compare` with a reference runs directory to also compare every field by run and filename. This adds `differences.json` and returns an error when readings differ.

### Generate, scan and verify from scratch

Use the [fixed-seed environment instructions](../2026-12-19-01-fixed-seed/README.md#reproduce-the-complete-experiment) in a dedicated Python installation. Replace `../TrustMarkID` in those setup commands with the absolute checkout path. Use Git, CPython 3.12.16, CPU PyTorch 2.7.1+cpu, torchvision 0.22.1+cpu, NumPy 2.3.5 and Pillow 13.0.0. Initialize model P before the loop so its checkpoints are present. Installation and model downloads need network access unless cached.

[repeat_independent.py](tools/repeat_independent.py) requires a new output directory. Set `REPO` and `FRESH` to actual paths, with `FRESH` outside the checkout. Allow at least 2.2 GB for the full loop in addition to dependencies and model files.

```console
python tools/repeat_independent.py FRESH --repo REPO --runs 10 --workers 4 --threads 2 --first-seed 21010000 --seed-step 10000
python -I tools/audit_independent.py FRESH --out FRESH/audit --verify-images --compare runs
python tools/recheck_accepted.py FRESH --repo REPO --out FRESH/cli.jsonl
```

The loop keeps each new set of images and its logs, removing temporary worker fragments after merging. It checks the installed package versions, generator inputs, model files and reader against the fixed report. Use `--verify-images` on a filesystem with distinct file IDs while generated files are available. [recheck_accepted.py](tools/recheck_accepted.py) opens every accepted file again through `tmid read --stats` with a fresh model per call, validates the complete result and writes one record per acceptance to a new JSON Lines file. It refuses to overwrite that file. A mismatch stops verification.
