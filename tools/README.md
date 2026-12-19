# Development tools

## Recording the installed TrustMark revision

Run [record_trustmark.py](record_trustmark.py) before each experiment that uses Adobe TrustMark. Keep the resulting JSON alongside the measurements. The tool requires Python 3.11 or newer and a non-editable Git installation of Adobe’s Python package. It reads the installation record locally with the standard library. It does not load the model or contact GitHub.

From the repository root, choose a new output path in an existing directory. The first command only records the environment. The second also launches your own experiment script with the same Python interpreter, current directory and remaining arguments.

```console
python tools/record_trustmark.py trustmark.json
python tools/record_trustmark.py run-01.json experiment.py --seed 17
```

The JSON stores the package `version`, the full installed `commit_id` and the `requested_revision` (null if unspecified). A branch name can resolve to a different commit on the next install. The commit ID identifies the source used for this run. URLs and script arguments stay out of the record. An existing file, missing Git metadata, unknown origin or write error stops the launch. The tool keeps the record and forwards the child’s exit status even if the experiment fails. Use the same installation throughout the run.

### Testing Adobe main

The project pins a tested revision. To study the current branch head, start with a separate environment containing the [normal installation](../README.md#installation). With Git on PATH, replace only TrustMark for the experiment. Force a fresh install because different revisions can share a package version.

```console
python -m pip install --force-reinstall --no-deps "trustmark @ git+https://github.com/adobe/trustmark.git@main#subdirectory=python"
python tools/record_trustmark.py main-run.json
```

To repeat a run, replace `main` in the install command with the recorded 40-character `commit_id`. The override assumes the installed dependencies still satisfy that revision. Retain the exact inputs, model variant, package environment and seeds with the experiment. The Git revision alone cannot reproduce model output.

## Generating unmarked controls

Use [generate_unmarked.py](generate_unmarked.py) to test for false detections on images that have never been watermarked. It draws 1,024 synthetic 512 × 512 RGB images and saves each source twice, as a lossless PNG and as a JPEG at quality 75 with 4:2:0 chroma subsampling. Both encodings use the same source pixels. Generation runs offline and requires no input images, TrustMark installation or model weights.

Run these commands from the repository root with a dedicated Python 3.12 environment. The [generator requirements](unmarked/requirements.txt) pin NumPy and Pillow to the reference versions.

```console
python -m pip install -r tools/unmarked/requirements.txt
python tools/generate_unmarked.py
```

The default output is `samples/` under the working directory. A full run writes 2,048 files from `0000.png` and `0000.jpg` through `1023.png` and `1023.jpg` (about 203 MB). Git ignores `samples/` at the repository root and under `tools/`. Keep generated files out of Git.

Pass an output directory and repeat `--source` to generate selected pairs. This example writes eight files under `build/unmarked/`.

```console
python tools/generate_unmarked.py build/unmarked --source 29 --source 152 --source 971 --source 973
```

Each index from 0 through 1023 uses the seed `20261219 + index`, so a single pair is identical to its counterpart in the full run. Indices cycle through rings on a gradient, filled shapes, text tables and multiscale noise textures. Text uses the bundled [DejaVu Sans Mono font](unmarked/DejaVuSansMono.ttf) and its [license](unmarked/DejaVu-LICENSE.txt).

The script creates the output directory as needed and refuses to overwrite any selected file. It reopens every output and checks two SHA-256 hashes against [reference.csv](unmarked/reference.csv). One covers the decoded RGB bytes and the other covers the encoded file. A different codec can change the file bytes while preserving the pixels. Font rendering can change the pixels themselves.

The reference platform uses Linux x86-64, CPython 3.12.16, FreeType 2.14.3, libraqm 0.11.0, libjpeg-turbo 3.2.0 and zlib 1.3.1. Exit code 0 means all checks matched. A mismatch or runtime error returns 1. Invalid arguments, an existing target or a missing reference entry return 2. Files already written remain available for inspection.

## Checking a GitHub release

TrustMarkID distributes the tagged source with no uploaded attachments. Local wheels are test inputs only. Run `check_release.py` with Python 3.11 or newer from the repository root. It requires only the standard library.

```console
python tools/check_release.py --directory release
python tools/check_release.py --assets "[]"
```

The first form inspects a dedicated upload directory that must already exist. The second takes the full JSON array of attachment names read from GitHub, including every page. The example shows an empty inventory. GitHub's automatically generated source downloads are separate.

The tool prints confirmation and exits 0 for an empty inventory. It rejects every unexpected entry, even a hidden file, a directory or a versioned name without an extension. Invalid input or a nonempty inventory produces a diagnostic and a nonzero exit code. The tool does not access the network or modify files.

## Matched recovery experiment

[Recovery tools](recovery/README.md) reproduce the paired model P study. The runner uses the repository's synthetic controls, verifies each block and resumes at the first missing checkpoint. The analysis rebuilds per-type outcome tables and wrong-ID catalogs from the audited CSVs. Use a separate output root for new measurements.
