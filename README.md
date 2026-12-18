# TrustMarkID

TrustMarkID uses [Adobe TrustMark](https://github.com/adobe/trustmark) to associate short IDs with images. The first working command previews an unsigned integer from `0` through `18446744073709551615`.

Install with Python 3.11 or newer from the repository root.

```console
python -m pip install .
tmid embed --dry-run missing.png 68719476736
```

```json
{"identifier":"68719476736","encoding":"UInt64","required_bits":68,"scheme":"BCH_4"}
```

A dry run requires an image argument but ignores both paths and loads no weights. The ID is a string in JSON to preserve all 64 bits. Leading zeros such as `007` denote text, which this preview does not yet accept.

## Reading a PNG

Run `tmid read marked.png` on a single opaque PNG. The command prints the unsigned integer and exits 0 on success. A missing or unsupported mark gives `not-detected` or `incompatible` on standard error and exits 1. Usage errors exit 2. Failed image or model operations exit 3. Adobe may download model P weights on first use. A successful read establishes format compatibility only. It cannot identify the author or authenticate the image.

See the [project brief](docs/dev/PROJECT.md) for the intended scope. Development uses [SDD Manager](SDD-MANAGER.md). See the [AI-assisted development disclosure](AI_DISCLOSURE.md).
