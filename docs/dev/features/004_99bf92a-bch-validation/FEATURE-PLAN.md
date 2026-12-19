# BCH validation delivery

**Campaign evidence.** The [archive index](README.md) identifies the current owners.

## Phase 8 — BCH validation

Start only from the accepted documentation merge on main after Phase 7 and complete tracking activation. Use a single feature branch and one v0.8.0 release. The [specification](FEATURE-SPEC.md) controls observable results.

| Milestone | Dependency | Deliverable and exit |
| --- | --- | --- |
| 8.1 Adobe dependency | Phase 7 | Pin and install Adobe Git. Record provenance. Verify distribution metadata, rejection of invalid packets and successful controls on the actual decoder. Review tools and packaging. |
| 8.2 Re-encoding distance | 8.1 | Compare 96 bits from one inference and expose the value on both commands. Verify all four schemes, nulls, incompatible frames, errors and an independently measured installed command. Review README and ordinary behavior. |
| 8.3 Phase review | 8.1 and 8.2 | Verify tests, packaging, type checks, lint, source-only inventory and current design. Incorporate into the main owners and record phase and campaign results. |

Integrate the exact passing tree, verify main and then prepare the version, release notes, tag and public GitHub release. Require matching tag target, release notes and empty uploaded asset list. No other phase is in scope.

## Layout

Reuse [project layout](../../layout.md). `pyproject.toml` owns distribution metadata. `tools/record_trustmark.py` and `tools/README.md` own experiment capture. In `tmid/src/tmid/` use `model_p.py` for measurement and the existing operation and CLI projection for delivery. Test metadata, experiment handling, packet validation, JSON and real inference in `tmid/tests/`. Keep the README and accepted design in their current locations. Store campaign evidence under `docs/dev/features/004_99bf92a-bch-validation/`. Keep historical datasets untouched.
