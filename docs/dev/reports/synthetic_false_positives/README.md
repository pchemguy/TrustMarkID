# Synthetic false positives

**[07 · One unmarked set across eight encodings](2026-12-19-07-unmarked-jpeg-series/README.md)** · One set of 10,240 sources yielded 81,920 files, one PNG and seven JPEGs per source. Adobe detected 1,645 (2.008%), and TrustMarkID accepted 103 (0.126%) and rejected 1,542. Across encodings, 1,529 distinct sources had a detection and 103 had an accepted ID. This set uses a separate seed range from the PNG and JPEG 75 pairs in report 04.

[Counts by quality](2026-12-19-07-unmarked-jpeg-series/README.md#false-positives-by-quality) · [Version bits](2026-12-19-07-unmarked-jpeg-series/README.md#ecc-version-bits) · [Accepted IDs](2026-12-19-07-unmarked-jpeg-series/accepted.md) · [Interactive report](2026-12-19-07-unmarked-jpeg-series/TrustMarkID-unmarked-jpeg-series.html)

**[04 · Corrected decoder on PNG and JPEG 75 pairs](2026-12-19-04-detection-audit/README.md)** · Adobe detected 428 of 20,480 unmarked files (2.090%) and TrustMarkID accepted 31 (0.151%). The files are PNG and JPEG pairs from 10,240 distinct sources. Of those sources, 422 had a detection in at least one format and 31 had an accepted ID.

[All 428 detections](2026-12-19-04-detection-audit/cases.md) · [Matched types and identifiers](2026-12-19-04-detection-audit/README.md#all-31-accepted-identifiers) · [First failing checks](2026-12-19-04-detection-audit/README.md#why-trustmarkid-rejected-397-detections) · [Searchable HTML](2026-12-19-04-detection-audit/TrustMarkID-detection-audit.html)

## Reports

Start with a report README for the method, results, scripts and reproduction instructions. Download the standalone HTML files to search detections or explore score cutoffs in a browser.

### Corrected BCH decoder

[07 · Unmarked PNG and JPEG series](2026-12-19-07-unmarked-jpeg-series/README.md) compares PNG with JPEG qualities 75, 50, 30, 20, 15, 10 and 5. Of 1,645 detections, 1,302 disagreed with the protected ECC selector and 1,197 had nonzero upper version bits. Both conditions occurred in 936 files. The [detection records](2026-12-19-07-unmarked-jpeg-series/evidence/detections.csv) include the payload, candidate type, validation outcome and differing bit positions.

[04 · Detection audit](2026-12-19-04-detection-audit/README.md) applies the corrected Adobe decoder and TrustMarkID 0.8.0 to each stored model P observation from the independent sets. It reports re-encoding differences, correction limits, rejection reasons and data types. Six sources were detected in both formats, yielding 428 - 6 = 422 distinct images.

[05 · Decoder scores and false positives](2026-12-19-05-logit-distributions/README.md) gives the three score distributions for the 428 detections and 31 accepted IDs. It tests cutoffs on separate unmarked and marked controls. A mean absolute score of at least 0.5 retained all 781 correct reads on marked files and two of the three wrong IDs on marked JPEGs. The [interactive comparison](2026-12-19-05-logit-distributions/TrustMarkID-logit-distributions.html) shows how the counts change with the cutoff.

### Incorrect recovery on marked images

[06 · Incorrect IDs that pass validation](2026-12-19-06-marked-recovery/README.md) examines ten sets of 1,024 marked sources. TrustMarkID accepted 31,942 of 71,680 reads, including 169 wrong IDs. The P10 cutoff of 0.5 caught 88 of those 169 errors and lost 35 correct reads. Among JPEGs from correctly decoded PNGs, it caught 41 of 120 errors. The marked files are separate from the unmarked controls above.

[All 169 wrong reads](2026-12-19-06-marked-recovery/cases.md) · [Cutoff comparison](2026-12-19-06-marked-recovery/TrustMarkID-marked-recovery.html) · [Per-case decisions](2026-12-19-06-marked-recovery/evidence/wrong.csv) · [All cutoff counts](2026-12-19-06-marked-recovery/evidence/cutoffs.csv)

### Image generation and model observations

The counts below describe the original experiment environments. Use report 04 for the corrected decoder on the independent sets.

| Experiment | Question | Distinct sources | Adobe detections | Accepted IDs |
| --- | --- | ---: | ---: | ---: |
| [01 · Fixed seed](2026-12-19-01-fixed-seed/README.md) | Does regenerating and decoding the same images change the result? | 1,024 | 62/2,048 (3.03%) per run | 5/2,048 (0.24%) per run |
| [02 · Independent seeds](2026-12-19-02-independent-seeds/README.md) | How much do results vary across ten disjoint image sets? | 10,240 | 513/20,480 (2.50%) | 35/20,480 (0.17%) |

The [BCH validation report](2026-12-19-03-bch-validation/README.md) replays the stored decisions with two Adobe revisions. The corrected decoder retained 428 detections and 31 accepted IDs across the independent files. This comparison uses the same samples and adds no observations to the table.

The ten fixed-seed runs returned byte-identical reading logs. All 62 payloads and five accepted IDs recurred on the same files. Four source images accounted for the five false IDs. The PNG and JPEG versions of source 0973 produced different accepted ASCII7 IDs.

In the independent experiment, each set contributed 1,024 new sources. Each set yielded 37 to 64 Adobe detections and 2 to 6 accepted IDs. The reported totals exclude the fixed set. A source is counted once in the source analysis even if both formats produce a detection. TrustMarkID accepted at least one format for 35/10,240 (0.34%) independent sources.

## Comparing the original image experiments

| Format | Fixed detections per run | Fixed accepted per run | Independent detections | Independent accepted |
| --- | ---: | ---: | ---: | ---: |
| PNG | 30 | 3 | 251 | 13 |
| JPEG | 32 | 2 | 262 | 22 |

All five false IDs in the fixed set used the full reported ECC capacity. In the independent sets, 30 of 35 did. Two used 3/4 and three used 0/3. A low correction count alone cannot establish that a watermark was embedded.

Re-encoding the candidate and counting differences over the first 96 bits offers a separate consistency check. This distance exceeded the scheme limit for four accepted IDs, including all three with zero reported corrections. The other 31 false IDs fell within the limit.

Each 512 by 512 RGB source yields a PNG and a quality-75 JPEG with 4:2:0 chroma subsampling. The four synthetic image families are rings, shapes, text tables and multiscale textures. The original experiments used unmarked images with no removal step. The observed rates apply to this generator and decoder configuration. The two encodings of a source are paired observations.

## Evidence and reproduction

| Report | Interactive report | Complete payloads | Accepted IDs | Counts |
| --- | --- | --- | --- | --- |
| Unmarked series | [HTML](2026-12-19-07-unmarked-jpeg-series/TrustMarkID-unmarked-jpeg-series.html) | [All 1,645 detections](2026-12-19-07-unmarked-jpeg-series/evidence/detections.csv) | [CSV](2026-12-19-07-unmarked-jpeg-series/evidence/accepted.csv) | [By quality](2026-12-19-07-unmarked-jpeg-series/evidence/quality.csv) |
| PNG and JPEG 75 pairs | [HTML](2026-12-19-04-detection-audit/TrustMarkID-detection-audit.html) | [All 428 detections](2026-12-19-04-detection-audit/evidence/detections.csv) · [397 rejections](2026-12-19-04-detection-audit/evidence/rejected.csv) | [CSV](2026-12-19-04-detection-audit/evidence/accepted.csv) | [CSV](2026-12-19-04-detection-audit/evidence/runs.csv) |
| Fixed seed | [HTML](2026-12-19-01-fixed-seed/TrustMarkID-false-positives.html) | [62 cases](2026-12-19-01-fixed-seed/audit/payloads.csv) · [All 620 detections](2026-12-19-01-fixed-seed/audit/payloads-by-run.csv) | [CSV](2026-12-19-01-fixed-seed/audit/accepted.csv) | [CSV](2026-12-19-01-fixed-seed/runs/summary.csv) |
| Independent seeds | [HTML](2026-12-19-02-independent-seeds/TrustMarkID-independent-seeds.html) | [All 513 detections](2026-12-19-02-independent-seeds/audit/payloads.csv) | [CSV](2026-12-19-02-independent-seeds/audit/accepted.csv) | [CSV](2026-12-19-02-independent-seeds/runs/summary.csv) |

Report 05 provides [per-file scores](2026-12-19-05-logit-distributions/evidence/scores.csv), [distributions](2026-12-19-05-logit-distributions/evidence/distributions.csv), [cutoff counts](2026-12-19-05-logit-distributions/evidence/cutoffs.csv) and [all 3,840 control readings](2026-12-19-05-logit-distributions/evidence/controls.csv).

The two original experiments use the [repository generator](../../../../tools/README.md#generating-unmarked-controls) and the same model P reader. Generated images and model weights are excluded. Each report has an offline audit. The scripts for experiment 02 import the reader and catalog helpers from experiment 01. Keep both directories together when checking out these reports.

For a new experiment, add a dated, numbered directory with its own README and include it in this index. Keep each experiment's individual cycles in `runs/run-NN/` subdirectories. Preserve published paths and checksum manifests.
