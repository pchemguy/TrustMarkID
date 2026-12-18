## Highlights

Add `--stats` to `tmid check` or `tmid read` for a one-line JSON result with six measurements from the same model P inference. See the mean and tenth percentile of absolute decoder scores, the weaker scheme-selection score, corrected bits, BCH capacity and ECC utilization. Only `read` includes identifier fields.

## Installation

Use Python 3.11 or newer. From a checkout of `v0.5.0`, run `python -m pip install .` and then `tmid --help`. This source release has no uploaded attachments. The first image operation may download Adobe model P weights. Previewing an ID needs no weights.

## Compatibility and limits

Ordinary commands, saved-copy checks and the payload format retain their existing behavior. The score magnitudes are uncalibrated. ECC utilization is a fraction. A negative detection or unknown scheme yields null correction fields. When an ID cannot be read, `read --stats` prints JSON and exits 1. Processing errors exit 3 without JSON. This opt-in path depends on Adobe decoder internals.

The live checks used TrustMark 0.9.2 and PyTorch 2.7.1 on Linux CPU. A readable identifier does not authenticate the image or establish who marked it.
