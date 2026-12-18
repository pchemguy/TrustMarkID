## Highlights

Preview, embed and read short ASCII identifiers on PNGs. `tmid check` classifies a watermark as compatible, incompatible or undetected. Leading zeros survive, and the new preservation switches control case, spaces and hyphens. Model P round trips exercised all four protected capacities.

## Installation

Use Python 3.11 or newer. From a checkout of `v0.2.0`, run `python -m pip install .` and then `tmid --help`. This source release has no uploaded attachments. The first image operation may download Adobe model P weights. Previewing an ID needs no weights.

## Compatibility and limits

The first release's integer PNGs remain readable. Check `tmid embed --dry-run missing.png acme-co` before writing. It previews `ACME_CO` by default. Use `--keep-dashes` for `ACME-CO`. The writer requires an unused PNG path and verifies the saved copy. Input must be opaque and single-frame. IDs must fit the 75-bit payload limit.

The live checks used TrustMark 0.9.2 and PyTorch 2.7.1 on Linux CPU. A readable identifier does not authenticate the image or establish who marked it.
