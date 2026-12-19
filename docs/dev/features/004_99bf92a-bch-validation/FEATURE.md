# BCH validation and measured inspection

**Campaign evidence.** The [archive index](README.md) identifies the current owners.

Operators need to distinguish how many bit positions Adobe reports correcting from how well the recovered packet agrees with the observation. In the [control replay](../../reports/synthetic_false_positives/2026-12-19-03-bch-validation/README.md), three unusable packets produced apparently valid IDs with an empty correction list. Use the upstream correction in all decoding paths. Give experimenters a repeatable way to name the actual implementation.

## Required outcomes

- Install Adobe's Python package from the [tested main revision](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac). Make deliberate branch-head experiments reproducible by recording the installed Git commit.
- Report `reencoding_distance` in `check --stats` and `read --stats`. Compare all 96 protected positions with a fresh encoding of the returned binary payload. Retain separate BCH accounting.
- Verify the invalid cases, valid packets under all schemes, the installed command and published package metadata.

## Boundaries

Retain the `sstt` format, strengths, model P, binary ECC, command streams and status rules. The corrected Adobe decoder decides detection for every path. Adding a JSON field affects consumers with exact schemas. No new acceptance threshold, confidence estimate, second inference, image mutation, PSNR option or change to existing experiment records is included.
