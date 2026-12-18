## Highlights

Read PNG and JPEG images by content and write a new copy in either format. The CLI applies EXIF orientation once, omits source metadata and checks the saved file. Both `.jpg` and `.jpeg` work in mixed case.

## Installation

Use Python 3.11 or newer. From a checkout of `v0.3.0`, run `python -m pip install .` and then `tmid --help`. This source release has no uploaded attachments. The first image operation may download Adobe model P weights. Previewing an ID needs no weights.

## Compatibility and limits

Use opaque single-frame images. JPEG compression can damage a watermark. A failed comparison exits 1 and retains the copy. Image or inference errors exit 3. Use a fresh output path for each attempt. Existing integer and text PNG identifiers remain readable.

The live checks used TrustMark 0.9.2 and PyTorch 2.7.1 on Linux CPU. A readable identifier does not authenticate the image or establish who marked it.
