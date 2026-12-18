## Highlights

Use `tmid remove marked.png -o cleaned.png` to attempt removal. The command writes a new PNG or JPEG and checks the saved copy with the same model P instance. It prints `not-detected` and exits 0 when no mark is detected. Any surviving detection prints `detected` and exits 1. Use `tmid check cleaned.png` for an independent classification.

## Installation

Use Python 3.11 or newer. From a checkout of `v0.4.0`, run `python -m pip install .` and then `tmid --help`. This source release has no uploaded attachments. The first image operation may download Adobe model P weights. Previewing an ID needs no weights.

## Compatibility and limits

Removal can alter visible detail. It neither requires a readable identifier nor guarantees erasure. Only removal requests the extra weights. The existing `embed`, `check` and `read` commands retain their behavior. Use opaque single-frame PNGs or JPEGs and a fresh destination. A processing failure exits 3 without a detection claim. Keep or discard any created file after inspecting the diagnostic.

The live checks used TrustMark 0.9.2 and PyTorch 2.7.1 on Linux CPU. A readable identifier does not authenticate the image or establish who marked it.
