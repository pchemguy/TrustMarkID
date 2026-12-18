# Inspection statistics for TrustMarkID v0.5.0

## Result

Phase 5 delivers `--stats` on `check` and `read`. The [command contract](../../SPEC.md#read-statistics) defines a single JSON record per completed inspection. Only `read` includes the identifier and encoding. The commands retain their ordinary output when the option is absent. Encoding, removal, image handling and the payload format are unchanged.

The [feature tasks](https://github.com/pchemguy/TrustMarkID/blob/cbf27ec132c832ebbbded0552f8cb126a8b378a9/docs/dev/FEATURE-TASKS.md) follow the [preparation merge](https://github.com/pchemguy/TrustMarkID/commit/cbf27ec132c832ebbbded0552f8cb126a8b378a9) on `main`. Work on `feature/001_53f6fd0-read-stats` is ready for integration into `main`. The [phase review](PHASE-REPORT.md) records the release decision.

| Work | Evidence |
| --- | --- |
| T-044–T-045 · [milestone 5.1](https://github.com/pchemguy/TrustMarkID/milestone/17) | [Decoder measurements](5.1.md) cover a single inference, raw magnitudes, data and parity corrections, all four BCH limits and hook cleanup. |
| T-046–T-048 · [milestone 5.2](https://github.com/pchemguy/TrustMarkID/milestone/18) | [Installed CLI](5.2.md) covers shared classification, six images, both output modes, errors and the isolated wheel. |
| T-049 · [milestone 5.3](https://github.com/pchemguy/TrustMarkID/milestone/19) | Review of the combined implementation, earlier commands, current design documents and release checks. |

## Reading the result

For the marked `007` PNG, the selected BCH decoder used 0 of 8 corrections. At JPEG quality 20 the same ID survived with 3 of 8 corrections, giving `ecc_utilization = 0.375`. At quality 10 the decoder selected another scheme and used 3 of 3 corrections. The frame was incompatible and no ID was returned. At quality 5 detection failed. The CLI retained the three signal measurements and returned null for each correction field.

These observations describe particular copies. They do not establish a safe compression setting or a probability of accurate recovery. The counts describe what the selected decoder did. They cannot establish the total damage to an unknown original, especially if the scheme bits changed.

## Verification

All 291 pytest cases passed, including 19 live cases. Ruff format and lint checks and strict mypy passed. An independent check of 1,000 score vectors agreed with NumPy. The installed commands also agreed with separately captured model scores and a known codeword. The source images retained their bytes.

Tests used Linux, Python 3.12.16, TrustMark 0.9.2, PyTorch 2.7.1 CPU, Pillow 13.0.0 and Adobe model P weights. Windows and GPU execution were untested. The opt-in measurements depend on the current Adobe decoder internals. Recheck the hook and BCH correction state with the live suite when upgrading dependencies.

The isolated candidate contained the six package modules and installed its entry point outside the checkout. Release checks accepted an empty upload directory and rejected an unexpected versioned filename. Repeat the [package and publication checks](../../PLAN.md#review-and-release) from the exact release commit.

## TODO

None.

The two delivery reviews and the phase review identified no outstanding defects or deferred work.
