## Highlights

Preview, embed and recover unsigned integers on PNG copies. `tmid embed --dry-run missing.png 68719476736` selects UInt64 and 68 protected bits. Smaller values through 68719476735 use UInt36 with stronger error correction.

Run `tmid embed original.png 42 -o marked.png` and `tmid read marked.png`. The writer verifies the saved copy before reporting success.

## Installation

Use Python 3.11 or newer. From a checkout of `v0.1.0`, run `python -m pip install .` and then `tmid --help`. This source release has no uploaded attachments. The first image operation may download Adobe model P weights. Previewing an ID needs no weights.

## Compatibility and limits

Inputs must be opaque single-frame PNGs. The output must be a new PNG. The default strength is 1.5. Check the result visually because even a verified watermark can change colors. Text, leading zeros and JPEG are outside this release.

The live checks used TrustMark 0.9.2 and PyTorch 2.7.1 on Linux CPU. A readable identifier does not authenticate the image or establish who marked it.
