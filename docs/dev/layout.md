# TrustMarkID repository layout

The repository root is the Python build root. [pyproject.toml](../../pyproject.toml) maps the public `tmid` command to `tmid.cli:main`, selects `tmid/src/tmid/` for the wheel and points pytest at `tmid/tests/`.

## Package and component tests

Source names are relative to `tmid/src/tmid/`. Test names are relative to `tmid/tests/`. The [component design](DECOMPOSITION.md) defines the internal interfaces and types.

| Component | Source | Owns | Focused tests |
| --- | --- | --- | --- |
| [Command line](SPEC.md#invocation) | `cli.py` | `main`, argument validation, help, output formatting, diagnostics and exit status | `test_cli.py` |
| [Application](DECOMPOSITION.md#inspection-and-verification) | `operations.py` | `inspect`, `inspect_image`, `inspect_with_stats`, `embed`, `remove`, image lifetime, `Inspection`, `InspectionStatus` and `VerificationError` | `test_operations.py` |
| [Identifier codec](DECOMPOSITION.md#identifier-codec) | `codec.py` | `plan`, `unpack`, `Kind`, `Identifier`, `Scheme`, `EncodingPlan`, `IdentifierError` and `PayloadError` | `test_codec.py` |
| [Image I/O](SPEC.md#image-files) | `images.py` | Pillow file handling, `load`, `save_new` and `ImageError` for both PNG and JPEG | `test_images.py` |
| [TrustMark adapter](SPEC.md#model-boundary) | `model_p.py` | `ModelP`, `Detection`, `ReadStats`, `ModelError`, single-decode score capture, BCH correction counts, protected re-encoding distance, Adobe version mapping and all model calls | `test_model_p.py` |

Keep `__init__.py` free of initialization work and public re-exports. Follow the [dependency direction](ARCHITECTURE.md#responsibilities-and-dependencies) when placing shared code.

- `cli.py` depends on `operations.py`. The application re-exports `plan` and exposes the original result and error types needed by the CLI.
- `codec.py` uses only the standard library. It owns the single implementation of the [payload format](spec/PAYLOAD.md), including the two-bit type codes, protected scheme selectors, integer widths and capacity rules. The adapter uses the codec's `Scheme` when translating Adobe versions.
- `operations.py` passes images between `images.py` and `model_p.py`. Within the package, only the adapter imports TrustMark, on demand. Image format handling stays in `images.py` for both embedding and removal.

## Integration tests and fixtures

| Path under `tmid/tests/` | Responsibility |
| --- | --- |
| `conftest.py` | Share pytest fixtures where multiple tests need the same image factory or controlled model response. Keep collection independent of model weights. |
| `fixtures/` | Keep reusable reference data, including the [identifier examples](spec/PAYLOAD.md#acceptance-examples), [fixed frames](spec/PAYLOAD.md#fixed-frames) and representative marked copies for compatibility checks. Record the source and expected result of retained samples. |
| `test_live.py` | Exercise real model P operations, independent Adobe fixtures and recovery from saved images. Keep these checks separate from controlled failures in the component tests. |
| `test_provenance.py` | Check the wheel’s Git requirement and the recorder’s origin validation, output safety, child invocation and exit status. |
| `test_install.py` | Exercise the installed console command in a clean environment outside the checkout. Exclude the checkout's `tmid/src/` from the child process's import path. |

Derive expected bits independently of the codec under test. Use pytest temporary directories for generated input, output and collision cases. Keep downloaded weights in Adobe's model storage outside the tracked sources.

## Build and test configuration

[pyproject.toml](../../pyproject.toml) owns the version, Python requirement, direct runtime dependencies, console script, Hatchling package selection and development tool settings. Declare Pillow for image imports. The direct TrustMark requirement uses an immutable Git revision and the Python subdirectory. Enable direct references in Hatchling metadata. Align coverage and type checking with `tmid/src/tmid/`, first-party import sorting with `tmid` and lint paths with `tmid/src/`, `tmid/tests/` and `tools/`.

The root configuration governs pytest discovery, imports, logging and warnings. Running pytest from the repository root or `tmid/` selects the same test suite.

## Documentation, tools and generated files

- [README.md](../../README.md) covers installation and command examples. [AGENTS.md](../../AGENTS.md) directs contributors to the governing documents and verified checks. `docs/dev/` holds the [project brief](PROJECT.md), design, [specification](SPEC.md), [delivery plan](PLAN.md) and this map. The detailed binary contract lives in `docs/dev/spec/PAYLOAD.md`.
- Root `tools/` holds development utilities. Document each in `tools/README.md` with its purpose, invocation, dependencies, inputs, outputs and side effects. Keep the installed package independent of this directory. [record_trustmark.py](../../tools/record_trustmark.py) writes the experiment’s Git identity alongside its results.
- Place local builds in `dist/`. Use [.gitignore](../../.gitignore) to exclude local builds, caches and generated test output. Keep the [release notes](PLAN.md#review-and-release) in root `RELEASE-NOTES.md`. GitHub distributes the tagged source.

Store milestone and phase reports in `docs/dev/reports/phases/<phase-id>/` as `<milestone-id>.md` and `PHASE-REPORT.md`. The project report lives in `docs/dev/reports/IMPLEMENTATION-REPORT.md`. Each feature directory under `docs/dev/features/` groups its scope, review evidence and implementation report.
