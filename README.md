# TrustMarkID

TrustMarkID uses [Adobe TrustMark](https://github.com/adobe/trustmark) to associate short IDs with images. Use an unsigned integer from `0` through `18446744073709551615`.

Install with Python 3.11 or newer from the repository root.

```console
python -m pip install .
tmid embed --dry-run missing.png 68719476736
```

```json
{"identifier":"68719476736","encoding":"UInt64","required_bits":68,"scheme":"BCH_4"}
```

A dry run requires an image argument but ignores both paths and loads no weights. The ID is a string in JSON to preserve all 64 bits. Leading zeros such as `007` denote text, which this preview does not yet accept.

## Marking a copy

```console
tmid embed source.png 42 -o marked.png
tmid read marked.png
```

The writer accepts a single opaque PNG and creates a new RGB PNG. It applies EXIF orientation and discards source metadata. Existing paths are never overwritten. Strength defaults to `1.5`. Use `--strength` with a finite positive number to override it. Model P applies its own scaling.

The command prints `verified` only after reopening the copy and matching its type and value. A mismatch exits 1. Files created before a failure remain on disk. Check the diagnostic for incomplete writes and retry with a new path.

## Reading a PNG

Run `tmid read marked.png` on a single opaque PNG. The command prints the unsigned integer and exits 0 on success. A missing or unsupported mark gives `not-detected` or `incompatible` on standard error and exits 1. Usage errors exit 2. Failed image or model operations exit 3. Adobe may download model P weights on first use. A successful read establishes format compatibility only. It cannot identify the author or authenticate the image.

See the [project brief](docs/dev/PROJECT.md) for the intended scope. Development uses [SDD Manager](SDD-MANAGER.md). See the [AI-assisted development disclosure](AI_DISCLOSURE.md).
