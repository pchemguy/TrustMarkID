## Highlights

TrustMarkID uses a four-bit protected prefix. Its high bit is the XOR of the two TrustMark version bits that select the ECC scheme. The other three bits identify the data type. A UInt64 payload uses prefix `1010` with `BCH_4`.

## Installation

Use Python 3.11 or newer. From a checkout of `v0.6.0`, run `python -m pip install .` and then `tmid --help`. This source release has no uploaded attachments. The first image operation may download Adobe model P weights. Previewing an ID needs no weights.

## Interpretation and limits

If Adobe detects a watermark but the prefix disagrees with the scheme, `tmid check` reports `incompatible` and exits 0. `tmid read` withholds the ID and exits 1. With `--stats`, both commands report the detected scheme and measurements. Embedding fails verification for such a mark and removal reports `detected`. Both commands retain the output copy.

A single selector bit flip changes the expected parity. Two flips preserve it. Adobe can fail to recover the mark or recover a different payload. Parity cannot repair the selector or authenticate the image.
