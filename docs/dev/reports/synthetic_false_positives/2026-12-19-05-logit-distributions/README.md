# Can decoder scores filter false positives?

19 December 2026 · TrustMarkID 0.8.0 · Model P · [Adobe commit 4c60b9fdb4](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac)

[Interactive comparison](TrustMarkID-logit-distributions.html) · [All 428 scores](evidence/scores.csv) · [Controls](evidence/controls.csv) · [Detection audit](../2026-12-19-04-detection-audit/README.md) · [Report index](../README.md)

**A low mean absolute score is a useful reason to question a read.** Requiring `mean_abs_logit ≥ 0.5` rejected all 31 false IDs in the audit and the one false ID in a fresh unmarked set. It retained all 781 correct reads in a separate experiment with known watermarks. It also retained **two of three wrong IDs** recovered from marked JPEGs. A high score cannot establish that the recovered ID is the one embedded.

## Scores on unmarked files

Adobe detected a watermark in 428 of 20,480 unmarked files from 10,240 sources. Six sources were detected in both formats, yielding 428 - 6 = 422 distinct images. Each file contributes its own scores. The 31 files TrustMarkID accepted are a subset of the 428. All 31 accepted IDs are false positives.

A **logit** is the decoder's signed score for one bit. A positive score gives a 1. Zero or a negative score gives a 0. The absolute value measures distance from that decision boundary. `mean_abs_logit` and `p10_abs_logit` are the mean and 10th percentile of the 100 absolute decoder scores in one file. `schema_min_abs_logit` is the smaller of the two absolute scores for the version bits that select the ECC scheme.

The percentiles below describe the distribution **across files**. For example, 0.011895 is the median across the 31 accepted files of each file's 10th percentile.

| Group | Metric | Mean | Min | P05 | P25 | Median | P75 | P95 | Max |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Detected (428) | `mean_abs_logit` | 0.116164 | 0.024262 | 0.032854 | 0.057588 | 0.090635 | 0.147275 | 0.280974 | 0.649520 |
| Detected (428) | `p10_abs_logit` | 0.020217 | 0.002872 | 0.005116 | 0.009418 | 0.015271 | 0.025940 | 0.053321 | 0.123319 |
| Detected (428) | `schema_min_abs_logit` | 0.067724 | 0.000053 | 0.003180 | 0.019601 | 0.044695 | 0.090460 | 0.187753 | 0.620352 |
| Accepted (31) | `mean_abs_logit` | 0.093738 | 0.027096 | 0.036049 | 0.044849 | 0.067113 | 0.103747 | 0.259476 | 0.321652 |
| Accepted (31) | `p10_abs_logit` | 0.014470 | 0.004915 | 0.005276 | 0.007630 | 0.011895 | 0.015723 | 0.035709 | 0.037791 |
| Accepted (31) | `schema_min_abs_logit` | 0.082041 | 0.000279 | 0.000833 | 0.035961 | 0.074127 | 0.101809 | 0.181588 | 0.417861 |

The [full distributions](evidence/distributions.csv) include sample standard deviations and additional percentiles. Percentiles use linear interpolation between adjacent sorted values at zero-based rank `(n - 1) × p` for fraction `p`. Comparisons use the unrounded scores.

## Which readings pass?

Each row tests **one** minimum independently. Counts show how many files meet or exceed that cutoff in the audit, a fresh unmarked set and a set with known watermarks.

| Minimum score | Audit detections | Audit false IDs | Fresh detections | Fresh false IDs | Correct IDs on marked files | Wrong IDs on marked files |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `mean_abs_logit ≥ 0.5` | 1/428 | 0/31 | 1/38 | 0/1 | 781/781 | 2/3 |
| `p10_abs_logit ≥ 0.05` | 25/428 | 0/31 | 4/38 | 0/1 | 781/781 | 2/3 |
| `schema_min_abs_logit ≥ 0.5` | 1/428 | 0/31 | 1/38 | 0/1 | 776/781 | 2/3 |

The cutoffs were chosen after inspecting the audit and before collecting the controls. The few unmarked detections above each cutoff had already failed TrustMarkID's format checks. Keep those checks in place. Requiring all three cutoffs together lost five correct reads and still admitted the same two wrong IDs.

The mean and 10th percentile both separated false IDs on unmarked files from correct reads in this sample. The lowest scores among correct reads were **3.398485** and **0.747050**, respectively. The fresh false ID's 10th percentile was **0.049379**, close to the cutoff of 0.05. The two scheme bits alone gave a weaker filter. Their minimum fell as low as **0.032577** on a correct read.

Use `mean_abs_logit < 0.5` as a candidate **review flag** for model P. Only one fresh unmarked file produced a false ID, so the experiment cannot establish a reliable false-positive rate after filtering. Test any automatic rejection rule on representative watermarked and unmarked images first. These scores have no calibrated interpretation as probabilities.

## Wrong IDs on marked images

All three sources below returned the expected ID from the marked PNG. Each JPEG was made directly from the marked pixels. The table also includes the one accepted ID from the fresh unmarked set. The recovered ASCII7 strings use JSON escapes to preserve control characters and spaces.

| Seed | JPEG quality | Embedded ID | Recovered ID | Mean absolute | 10th percentile | Scheme minimum | Meets all three minima |
| ---: | ---: | --- | --- | ---: | ---: | ---: | --- |
| 23010110 | 5 | `x007046` | <code>",f-&#92;u0012b@[h;t"</code> | 0.226195 | 0.026590 | 0.008376 | No |
| 23010202 | 30 | `x000000010` | <code>"xp=4&#92;u0010 &#92;u00100&#92;u00100"</code> | 5.249560 | 0.892791 | 3.947230 | Yes |
| 23010246 | 20 | `A0000000054` | <code>"b!&#92;u0006,&#92;t&#92;u0015&#92;u0004!/"</code> | 1.939468 | 0.373291 | 2.448547 | Yes |
| 23020954 | 75 | Unmarked | <code>" 6.&#92;u0015&#96;8&#92;u001a&#92;u007fM]"</code> | 0.313690 | 0.049379 | 0.035973 | No |

For seed `23010110`, Adobe selected `BCH_3` even though the watermark used `BCH_5`. For the other two marked files it selected the correct scheme, `BCH_3`. For all four files, `tmid read --stats` returned `compatible`, `BCH_3`, three corrections out of three and a re-encoding distance of three. The distance measures agreement with the **recovered** codeword. It cannot verify the embedded value.

Seed `23010202` illustrates the tradeoff. Its wrong ID scored above 26 correct reads by mean absolute score, four by 10th percentile and 95 by scheme minimum. Raising any one of these minima enough to reject that ID would also discard at least that many correct reads here. Only three wrong IDs were observed. This experiment does not cover removal or overwriting.

## Controls and reproducibility

The [source generator](../../../../../tools/generate_unmarked.py) produced disjoint sets of 512 × 512 RGB images with rings, shapes, text tables and textures. Every image was saved and reopened before decoding.

- **Unmarked controls.** Seeds 23020000–23021023 yielded 1,024 PNG and JPEG pairs at JPEG quality 75. Adobe detected 23 PNGs and 15 JPEGs. One source appeared in both groups. TrustMarkID rejected 37 detections and accepted one JPEG.
- **Marked controls.** Seeds 23010000–23010255 yielded 256 sources, 16 per image family and ECC scheme combination. TrustMarkID selected the scheme from the identifier. The experiment covered all five data types, used model P in binary mode with ECC and strength 1.5, and saved one PNG and six separate JPEGs per embedding. All JPEGs used 4:2:0 chroma subsampling. A correct read required the expected scheme, full payload, type and value.

| Marked format | Files | No detection | Incompatible | Wrong ID | Correct ID |
| --- | ---: | ---: | ---: | ---: | ---: |
| PNG | 256 | 64 | 1 | 0 | 191 |
| JPEG 75 | 256 | 64 | 1 | 0 | 191 |
| JPEG 50 | 256 | 77 | 0 | 0 | 179 |
| JPEG 30 | 256 | 113 | 1 | 1 | 141 |
| JPEG 20 | 256 | 173 | 3 | 1 | 79 |
| JPEG 10 | 256 | 252 | 4 | 0 | 0 |
| JPEG 5 | 256 | 251 | 4 | 1 | 0 |
| **Total** | **1,792** | **994** | **14** | **3** | **781** |

The experiment used the model directly and retained every embedding attempt, including those whose PNG failed verification. None of the 64 texture sources produced a correct read in any format. The 781 correct reads are the baseline before applying a score filter. Multiple encodings of a source are related observations.

### Rebuild the tables and viewer

From the repository root, use Python 3.11 or newer and a new output directory. This step requires only the standard library.

```console
python docs/dev/reports/synthetic_false_positives/2026-12-19-05-logit-distributions/summarize.py docs/dev/reports/synthetic_false_positives/2026-12-19-05-logit-distributions/evidence/controls.csv score-output
```

[The summary script](summarize.py) verifies the [corrected detections](../2026-12-19-04-detection-audit/evidence/detections.csv), the [run inventory](../2026-12-19-02-independent-seeds/runs/checks.csv) and ten log hashes. It joins each detection by run and filename and checks the seed, family, format and all 100 raw bits. Only the three scores come from the original inference records. The corrected decoder determines detection and acceptance.

The script writes [per-file scores](evidence/scores.csv), [distributions](evidence/distributions.csv), [cutoff counts](evidence/cutoffs.csv) and a copy of the [standalone HTML viewer](TrustMarkID-logit-distributions.html) with refreshed data. Download the HTML and open it locally to test a different minimum.

### Regenerate the controls

Use a CPU installation of the [pinned project dependencies](../../../../../pyproject.toml) and two new filenames. The recorded environment used Python 3.12.16, PyTorch 2.7.1+cpu, torchvision 0.22.1+cpu, Pillow 13.0.0 and NumPy 2.3.5. The [revision record](trustmark.json) identifies the installed Adobe code.

```console
python tools/record_trustmark.py score-revision.json docs/dev/reports/synthetic_false_positives/2026-12-19-05-logit-distributions/controls.py score-controls.csv
```

[The control script](controls.py) uses the repository's generator and model code. It may download the model weights on first use. It keeps images in memory and writes a CSV with file hashes, expected and recovered identifiers, outcomes, scores and correction statistics. Treat identifiers as text. To analyze a new run, supply its CSV to `summarize.py` in place of the archived CSV. [SHA256SUMS.txt](SHA256SUMS.txt) covers the archived report, scripts and evidence.
