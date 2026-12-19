# Matched recovery tools

[Protocol](../../docs/dev/reports/marked_recovery/plan/FEATURE-SPEC.md) | [Sampling design](../../docs/dev/reports/marked_recovery/plan/FEATURE_ARCHITECTURE.md) | [Delivery plan](../../docs/dev/reports/marked_recovery/plan/FEATURE-PLAN.md)

Run from the repository root. Install the project dependencies in [pyproject.toml](../../pyproject.toml) and use the Adobe Git revision and model P weights identified in [the control environment](../../docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/observations/environment.json). Use a CPU environment, matching the recorded Python, Pillow, NumPy and PyTorch versions. The Adobe cache must already contain the model files. A normal model P invocation can populate that cache. The repository contains the [control PNG observations](../../docs/dev/reports/synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/observations/png.csv), generator and font needed to reproduce the sources.

## Collect a cell

A cell is one supported combination of type and scheme. The example writes to a new scratch directory named `measured`. The [revision recorder](../README.md#recording-the-installed-trustmark-revision) records the installed Git dependency before launching the scan. Its first argument must be a new path. Use a separate record on every invocation. The runner also stores the revision in the cell's environment metadata before any inference.

```console
python tools/record_trustmark.py uint36-run.json tools/recovery/run.py measured UInt36 BCH_SUPER
python -c "from shutil import copyfile; copyfile('uint36-run.json', 'measured/UInt36/BCH_SUPER/trustmark.json')"
python tools/recovery/analysis.py measured UInt36
```

For a text type run all four cells before calling the analysis. Save each matching revision record as `trustmark.json` in its own cell directory after the scan. Leave the output root unchanged between cells.

| Type | Schemes | Sources per cell | Files per cell |
| --- | --- | ---: | ---: |
| UInt36 | BCH_SUPER | 10,240 | 81,920 |
| UInt64 | BCH_4 | 10,240 | 81,920 |
| ASCII5, ASCII6, ASCII7 | BCH_SUPER, BCH_5, BCH_4, BCH_3 | 2,560 | 20,480 |

[design.py](design.py) assigns seeds and typed values deterministically. [run.py](run.py) validates the production encoding plan, regenerates each original, embeds the ID, reopens the eight encodings, replays all 100-bit decisions and regenerates every wrong acceptance for exact comparison. Repeated checks contribute no extra observations. The scan creates no image files. Eight CPU workers with one inference thread each are the default. Use `--workers 1` through `--workers 8` to control memory. Allow only one writer per cell.

## Restart and verify

Each cell contains `environment.json` and ten gzip CSV files. The matching JSON files record input and data digests, counts and wrong-case verification. The JSON marker is written last. A CSV without its marker is incomplete. A restart replaces that unfinished CSV. The runner refuses changed code, inputs or a mismatched completed block. Investigate discrepancies in a separate output root. Do not merge partial outputs. An interrupted atomic write can leave a hidden `.partial-*` temporary file, which is excluded from the data.

```console
python tools/record_trustmark.py ascii5-first.json tools/recovery/run.py measured ASCII5 BCH_SUPER --stop-after 1
python tools/record_trustmark.py ascii5-resume.json tools/recovery/run.py measured ASCII5 BCH_SUPER
python tools/record_trustmark.py ascii5-check.json tools/recovery/run.py measured ASCII5 BCH_SUPER --verify
```

The second command replays all checkpointed packets and measures missing blocks. The last command requires all blocks and replays the archived decisions without running the neural model. It still requires the matching environment and cache. Use `--stop-after N` to limit either operation to the first N blocks. Keep the revision record from the completed invocation.

## Analyze a type

[analysis.py](analysis.py) requires only Python's standard library and the repository controls. It verifies every block digest and outcome count, then creates or replaces the type's `README.md`, `cases.md`, `outcomes.csv`, `corrections.csv`, `filters.csv` and `wrong.csv`. Run on a scratch copy to preserve published reports. The `all` scope includes all PNGs and JPEGs. The `verified` scope includes only JPEGs whose PNG was correct before filtering. Dimensions are separate aggregations. Never sum across scopes or dimensions.

All encoded packets and digest fields are text. The two ID columns store JSON strings including for integers. Raw decisions at positions 96 and 97 give `upper_bits`. The final two determine the scheme. `selector_errors` compares them with the embedded selector. `errors_96` compares hard decisions with the embedded codeword, while `reencoding_distance` compares them with the recovered codeword. The labels `none`, `upper`, `full` and `either` refer to current validation, requiring upper bits 00, requiring at least one unused correction, and requiring both. A value of 1 in a rejection column means the corresponding rule would suppress that wrong ID. The CLI does not apply any of these extra rules.

Run the offline tests with `python -m pytest tools/recovery`. They require the project development dependencies and do not download models.
