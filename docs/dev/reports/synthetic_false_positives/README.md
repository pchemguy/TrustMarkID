# Synthetic false positives

How often does an unmarked image produce a valid-looking ID? Adobe TrustMark model P returned a candidate for **513/20,480 (2.50%)** files in the independent test. TrustMarkID accepted **35/20,480 (0.17%)**. All were false positives.

## Reports

Start with a report README for the method, results, scripts and reproduction instructions. Download the corresponding standalone HTML file and open it in a browser to search by filename, identifier or payload bits.

| Experiment | Question | Distinct sources | Adobe detections | Accepted IDs |
| --- | --- | ---: | ---: | ---: |
| [01 · Fixed seed](2026-12-19-01-fixed-seed/README.md) | Does regenerating and decoding the same images change the result? | 1,024 | 62/2,048 (3.03%) per run | 5/2,048 (0.24%) per run |
| [02 · Independent seeds](2026-12-19-02-independent-seeds/README.md) | How much do results vary across ten disjoint image sets? | 10,240 | 513/20,480 (2.50%) | 35/20,480 (0.17%) |

The [BCH validation report](2026-12-19-03-bch-validation/README.md) replays the stored decisions with two Adobe revisions. The corrected decoder retained 428 detections and 31 accepted IDs across the independent files. This comparison uses the same samples and adds no observations to the table.

The ten fixed-seed runs returned byte-identical reading logs. All 62 payloads and five accepted IDs recurred on the same files. Four source images accounted for the five false IDs. The PNG and JPEG versions of source 0973 produced different accepted ASCII7 IDs.

In the independent experiment, each set contributed 1,024 new sources. Each set yielded 37 to 64 Adobe detections and 2 to 6 accepted IDs. The reported totals exclude the fixed set. A source is counted once in the source analysis even if both formats produce a detection. TrustMarkID accepted at least one format for 35/10,240 (0.34%) independent sources.

## Comparing the measurements

| Format | Fixed detections per run | Fixed accepted per run | Independent detections | Independent accepted |
| --- | ---: | ---: | ---: | ---: |
| PNG | 30 | 3 | 251 | 13 |
| JPEG | 32 | 2 | 262 | 22 |

All five false IDs in the fixed set used the full reported ECC capacity. In the independent sets, 30 of 35 did. Two used 3/4 and three used 0/3. A low correction count alone cannot establish that a watermark was embedded.

Re-encoding the candidate and counting differences over the first 96 bits offers a separate consistency check. This distance exceeded the scheme limit for four accepted IDs, including all three with zero reported corrections. The other 31 false IDs fell within the limit.

Each 512 by 512 RGB source yields a PNG and a quality-75 JPEG with 4:2:0 chroma subsampling. The four synthetic image families are rings, shapes, text tables and multiscale textures. No image is watermarked or passed through removal. The observed rates apply to this generator and decoder configuration. The two encodings of a source are paired observations.

## Evidence and reproduction

| Report | Interactive report | Complete payloads | Accepted IDs | Per-run counts |
| --- | --- | --- | --- | --- |
| Fixed seed | [HTML](2026-12-19-01-fixed-seed/TrustMarkID-false-positives.html) | [62 cases](2026-12-19-01-fixed-seed/audit/payloads.csv) · [All 620 detections](2026-12-19-01-fixed-seed/audit/payloads-by-run.csv) | [CSV](2026-12-19-01-fixed-seed/audit/accepted.csv) | [CSV](2026-12-19-01-fixed-seed/runs/summary.csv) |
| Independent seeds | [HTML](2026-12-19-02-independent-seeds/TrustMarkID-independent-seeds.html) | [All 513 detections](2026-12-19-02-independent-seeds/audit/payloads.csv) | [CSV](2026-12-19-02-independent-seeds/audit/accepted.csv) | [CSV](2026-12-19-02-independent-seeds/runs/summary.csv) |

Both experiments use the [repository generator](../../../../tools/README.md#generating-unmarked-controls) and the same model P reader. Generated images and model weights are excluded. Each report has an offline audit. The scripts for experiment 02 import the reader and catalog helpers from experiment 01. Keep both directories together when checking out these reports.

For a new experiment, add a dated, numbered directory with its own README and include it in this index. Keep each experiment's individual cycles in `runs/run-NN/` subdirectories. Preserve published paths and checksum manifests.
