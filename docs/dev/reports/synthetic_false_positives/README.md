# Synthetic false positives

These experiments measure how often Adobe TrustMark model P detects a payload and TrustMarkID accepts an identifier in synthetic images that have never been watermarked. Each 512 by 512 RGB source yields a PNG and a quality-75 JPEG with 4:2:0 chroma subsampling. Both files come directly from the source pixels.

## Reports

| Report | Question | Distinct sources | Adobe detections | Accepted IDs |
| --- | --- | ---: | ---: | ---: |
| [01 · Fixed seed](2026-12-19-01-fixed-seed/README.md) | Does repeating generation and decoding change the result? | 1,024 | 62/2,048 (3.03%) per run | 5/2,048 (0.24%) per run |

The ten fixed-seed runs returned byte-identical per-file logs. All 62 payloads and five accepted identifiers recurred on the same files. Four source images accounted for the five false IDs. Different encodings of source 0973 produced different accepted ASCII7 identifiers.

## Reading the reports

Each report directory contains a README, standalone HTML, scripts, input fingerprints, complete JSON Lines readings and CSV tables. Start with the report README. For interactive filtering, download its HTML and open it locally. Generated images and model weights are excluded.

An Adobe detection means the BCH decoder returned a candidate payload. TrustMarkID checks the protected copy of the scheme selector and the identifier format. Each acceptance is a false positive by construction. The two formats of one source are paired observations. Repeating the same input measures repeatability without increasing the number of independent sources.

## Reproduction

Use the [repository generator](../../../../tools/README.md#generating-unmarked-controls) and the software versions in the selected report. Run the offline audit from its report directory. To rerun the experiment from a repository checkout, pass the absolute checkout path to the script's `--repo` option and use a new output directory outside Git. The fixed-seed README also gives commands for a separately extracted copy next to a TrustMarkID checkout.

Each dated, numbered directory is one complete experiment. Its `runs/run-NN/` directories contain individual cycles. Keep the paths of published reports stable so that links, script imports and checksum manifests remain valid.
