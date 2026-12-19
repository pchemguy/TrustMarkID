# TrustMarkID false positives on unmarked images

19 December 2026 · Model P · TrustMarkID 0.7.0 · Adobe TrustMark 0.9.2

The [interactive report](TrustMarkID-false-positives.html) lists every run and all 62 candidate payloads. Open the file locally in a browser. Select any file to see its exact payload, the raw and re-encoded packets, all six statistics and the reason for the decision. The filters run locally. All measurements are also available as CSV or JSON Lines.

## Findings

All ten clean runs reproduced the original results. Each row below is the result of **one complete run**. The original measurements serve only as the comparison baseline.

| Format | Files | Adobe detected | TrustMarkID rejected | TrustMarkID accepted |
| --- | ---: | ---: | ---: | ---: |
| PNG | 1,024 | 30 (2.93%) | 27 | 3 (0.29%) |
| JPEG, quality 75 | 1,024 | 32 (3.13%) | 30 | 2 (0.20%) |
| Combined | 2,048 | 62 (3.03%) | 57 | 5 (0.24%) |

Over 20,480 reads, the decoder returned 620 candidate payloads, of which TrustMarkID rejected 570 and accepted 50. The ten complete per-file logs were byte-identical. There were 62 distinct payloads and five distinct accepted identifiers. Every individual case recurred in all ten runs. Counts and rates had zero observed variation between runs.

The 1,024 synthetic sources were fixed. Each produced two related files. Adobe returned a payload for 58 sources in at least one format, including both formats for 0811, 0847, 0973 and 0980. TrustMarkID accepted four sources in at least one format (4/1,024 or 0.39%). Source 0973 produced two different accepted IDs. The rates describe this corpus and software stack. Repeating the runs measures repeatability and adds no new source images.

## Per-run measurements

| Run | PNG detected | PNG accepted | JPEG detected | JPEG accepted | Total detected | Total accepted | Generate (s) | Scan (s) | Total (s) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30 | 3 | 32 | 2 | 62 | 5 | 8.290 | 57.881 | 66.171 |
| 2 | 30 | 3 | 32 | 2 | 62 | 5 | 8.895 | 58.811 | 67.707 |
| 3 | 30 | 3 | 32 | 2 | 62 | 5 | 8.238 | 55.896 | 64.133 |
| 4 | 30 | 3 | 32 | 2 | 62 | 5 | 8.988 | 55.210 | 64.198 |
| 5 | 30 | 3 | 32 | 2 | 62 | 5 | 9.123 | 62.884 | 72.008 |
| 6 | 30 | 3 | 32 | 2 | 62 | 5 | 10.784 | 64.592 | 75.376 |
| 7 | 30 | 3 | 32 | 2 | 62 | 5 | 8.834 | 54.460 | 63.294 |
| 8 | 30 | 3 | 32 | 2 | 62 | 5 | 9.671 | 57.829 | 67.500 |
| 9 | 30 | 3 | 32 | 2 | 62 | 5 | 10.144 | 59.508 | 69.652 |
| 10 | 30 | 3 | 32 | 2 | 62 | 5 | 9.121 | 61.566 | 70.687 |

## Accepted false identifiers

| File | Type | Identifier | Scheme | Mean absolute logit | ECC used |
| --- | --- | --- | --- | ---: | ---: |
| `0029.png` | UInt64 | `7543461550553357338` | BCH_4 | 0.096655 | 4/4 |
| `0152.jpg` | UInt64 | `15416648474495914649` | BCH_4 | 0.072595 | 4/4 |
| `0971.png` | ASCII7 | `8\x0Fe~1d;t\x15o` | BCH_3 | 0.062380 | 3/3 |
| `0973.jpg` | ASCII7 | `{,4j;f\x07[\x16Y` | BCH_3 | 0.169078 | 3/3 |
| `0973.png` | ASCII7 | `b\x07%k(m?{\x17X` | BCH_3 | 0.191995 | 3/3 |

Each `\xHH` escape gives the hexadecimal value of one control character. All five cases used 100% of their respective BCH correction capacities. These observations alone cannot establish a safe rejection threshold.

## All Adobe detections

The [payload catalog](audit/payloads.csv) has one row per distinct file and payload result, including the run numbers. The [full detection log](audit/payloads-by-run.csv) lists each of the 620 detections with its run number. The [accepted subset](audit/accepted.csv) contains the five compatible frames.

| ECC scheme | Adobe detected | Rejected | Accepted |
| --- | ---: | ---: | ---: |
| BCH_4 | 19 | 17 | 2 |
| BCH_3 | 43 | 40 | 3 |

Each run produced 45 selector mismatches, five missing or misaligned text terminators, five nonzero partial groups in ASCII6 padding and two invalid integer widths. BCH_SUPER and BCH_5 yielded no detections. All images were unmarked, so each positive at either stage was false.

When importing CSV, set the identifiers, version, prefix and bit columns to text to preserve leading zeros and long integers. JSON Lines preserves all strings and numerical statistics. The HTML rounds scores for display.

| Field | Interpretation |
| --- | --- |
| `raw_bits` or `raw_100_bits` | 100 model decisions. A score greater than zero gives 1. The first 96 bits contain the payload and ECC. The final four are unprotected version bits. |
| `version`, `scheme` | The two low version bits select the BCH scheme. |
| `payload` or `payload_bits` | Exact binary result returned by Adobe for a detection. This includes the protected `sstt` prefix, value, any terminator and padding. ECC and version bits are separate. |
| `protected_prefix`, `selector_match` | The protected `ss` copies the two-bit ECC selector. TrustMarkID also validates the type `tt` and the encoded value. |
| `status`, `reason` | `not-detected` means no Adobe detection. `incompatible` records the first TrustMarkID rejection reason. `compatible` means the decoder and all framing checks accepted the ID. |
| `mean_abs_logit`, `p10_abs_logit` | Mean and inclusive 10th percentile of the absolute values of all 100 decoder scores. A logit is the raw model score for one bit before thresholding. |
| `schema_min_abs_logit` | Smaller of the two absolute scores used to select the ECC scheme. |
| `corrected_bits`, `correction_capacity`, `ecc_utilization` | Number of BCH error locations reported by the decoder, the scheme limit and their ratio. All three are null when no payload is detected. |
| `reencoded` or `reencoded_100_bits`, `protected_distance` | Adobe's binary re-encoding of the candidate and the Hamming distance to the raw decisions over the first 96 bits. The script performs this calculation entirely in memory. |
| `logits_sha256` | SHA-256 of the 100 scores in packet order, encoded as little-endian float32 values. Only the fingerprint is stored for the full score vector. |
| `file_sha256`, `pixel_sha256` | SHA-256 of each file and of its decoded RGB pixel bytes. |

The BCH count and re-encoding distance differed for seven rejected detections. They agreed for each accepted ID. The two quantities are recorded separately because an unmarked image has no embedded ground truth against which to count corruption.

## Verify the supplied evidence offline

Use Python 3.12 from the extracted archive root. The audit uses only the standard library.

```console
python tools/audit_runs.py runs --out audit-check
```

The script reads the per-file logs and the four baseline files in `baseline/`, validates the stored hashes and summaries, recomputes the counts and compares each reading with run 01 and the archived observation. It writes five files to the output folder and replaces any same-named audit files there. Use a new output folder to preserve the supplied results. An incomplete or inconsistent log raises an error. Check `differences.json` for changes in the measured results. The supplied audit found zero differences.

The archived experiment includes file and pixel hashes, outcomes and six statistics for every input, type and ID for accepted reads, and raw and re-encoded packets for Adobe detections. Its candidate payload is the leading, scheme-sized part of the re-encoded packet. The archived experiment lacks full score fingerprints and raw packets for negative reads. Those comparisons are possible across the ten new runs.

## Reproduce the complete experiment

Use a separate, clean checkout of [TrustMarkID at 35e9f2c](https://github.com/pchemguy/TrustMarkID/tree/35e9f2c62754f81ae0565425e38adaa18e2a9ebe) with Git metadata. The script imports the checkout's internal API directly. The commands below assume a sibling directory named `TrustMarkID`. Run them from the extracted archive root in a dedicated Python environment. Git must be on the path.

1. Install the CPU runtime and generator dependencies. The tested machine ran Linux x86-64 with CPython 3.12.16. The reference image libraries were FreeType 2.14.3, libraqm 0.11.0, libjpeg-turbo 3.2.0 and zlib 1.3.1. Different codecs or font renderers can change the image hashes.

```console
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.7.1+cpu torchvision==0.22.1+cpu
python -m pip install -r ../TrustMarkID/tools/unmarked/requirements.txt trustmark==0.9.2 lightning==2.6.6 pytorch-lightning==2.6.6 torchmetrics==1.9.0
```

2. Initialize model P once so that any downloads finish before parallel workers start. The model files must be available to the installed TrustMark package. Check their hashes in [environment.json](runs/environment.json). Package installation and model downloads require network access unless all dependencies are cached.

```console
python -c "import sys; sys.path.insert(0,'../TrustMarkID/tmid/src'); from tmid.model_p import ModelP; ModelP()"
```

3. Run the full loop, then verify every generated file on disk.

```console
python -u tools/repeat_unmarked.py fresh --repo ../TrustMarkID --runs 10 --workers 4 --threads 2
python tools/audit_runs.py fresh --out fresh-audit --verify-images
```

`tools/repeat_unmarked.py` requires a new output directory and refuses to reuse an existing one. Allow at least 2.2 GB for images and logs in addition to the Python runtime and model files. The loop creates ten sequential run directories and leaves all images in place. It removes its temporary per-worker log fragments after merging them. It never writes to the checkout, embeds a watermark or runs removal. Use a directory outside Git.

- Each run invokes the repository generator in four processes with disjoint groups of 256 source indices. The generator draws a 512 by 512 RGB source from seed `20261219 + index` and independently encodes a PNG and a quality-75 JPEG with 4:2:0 chroma subsampling. There are 256 sources each of rings, shapes, text tables and textures. The generator reopens every output and verifies both SHA-256 values against the repository reference.
- After generation, four newly spawned CPU processes each load a fresh model P and read 512 files individually using binary mode and ECC. The same image-loading, decoding, statistics and classification functions as `tmid read --stats` run in process. The script captures scores from the actual forward pass. It reads every new file and checks both hashes again.
- The audit confirmed separate files by device and inode and rehashed all 20,480 generated files. Use `--verify-images` only where the images are present and the filesystem supplies distinct file IDs. The archive excludes the images and model weights.
- The original baseline and an aborted setup attempt that failed before logging a reading are excluded from the ten complete runs.

## Evidence index

| Path | Contents |
| --- | --- |
| [runs/summary.csv](runs/summary.csv) | Counts, percentages and distinct source counts by run and format. |
| [runs/checks.csv](runs/checks.csv) | UTC start times, generation and scan durations, worker process IDs and SHA-256 hashes of each log. Timing excludes the separate final audit. |
| [runs/environment.json](runs/environment.json) | Software versions, checkout revision, input and script hashes, model file hashes and process settings. |
| `runs/run-NN/` | Generator verification log, `readings.jsonl` with 2,048 records and `detections.jsonl` with 62. Run-specific metadata is stored separately for exact content comparisons. |
| [audit/comparisons.csv](audit/comparisons.csv) | Mismatch counts against run 01 and the baseline. Run 01 also serves as the self-check. |
| [audit/differences.json](audit/differences.json) | Per-file field names for any differences. Empty for the completed experiment. |
| `baseline/` | Earlier measurements, detection packets, accepted CLI results and image checksum manifest. The original archive SHA-256 is `5f00dcce9073f2d40a621522d1d0a50f01b0e48ba04b2781bb11513ffdf1c021`. |
| `loop.log`, `audit.log` | Terminal output from the complete loop and the on-disk audit. |
| `SHA256SUMS.txt` | SHA-256 digest of every other file in this archive. |
