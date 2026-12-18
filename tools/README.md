# Development tools

## Checking a GitHub release

TrustMarkID distributes the tagged source with no uploaded attachments. Local wheels are test inputs only. Run `check_release.py` with Python 3.11 or newer from the repository root. It requires only the standard library.

```console
python tools/check_release.py --directory release
python tools/check_release.py --assets "[]"
```

The first form inspects a dedicated upload directory that must already exist. The second takes the full JSON array of attachment names read from GitHub, including every page. The example shows an empty inventory. GitHub's automatically generated source downloads are separate.

The tool prints confirmation and exits 0 for an empty inventory. It rejects every unexpected entry, even a hidden file, a directory or a versioned name without an extension. Invalid input or a nonempty inventory produces a diagnostic and a nonzero exit code. The tool does not access the network or modify files.
