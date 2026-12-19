# Recovery experiment plan

[Protocol](FEATURE-SPEC.md) · [Design](FEATURE_ARCHITECTURE.md)

## Workload

Each phase tests one type on the same 10,240 sources and writes 81,920 observations. Each text scheme contributes exactly 20,480 reads. Each integer scheme contributes 81,920. Five phases cover 14 cells, 140 restartable blocks, 51,200 embeddings and 409,600 primary reads. Replays and repeat checks are validation only.

| Phase | Delivery milestone | Schemes in execution order | Review milestone | Branch |
| --- | --- | --- | --- | --- |
| 9 UInt36 recovery | 9.1 UInt36 results | BCH_SUPER | 9.2 UInt36 review | `feature/005_657ce32-recovery/phase-9-uint36` |
| 10 UInt64 recovery | 10.1 UInt64 results | BCH_4 | 10.2 UInt64 review | `feature/005_657ce32-recovery/phase-10-uint64` |
| 11 ASCII5 recovery | 11.1 ASCII5 results | BCH_SUPER, BCH_5, BCH_4, BCH_3 | 11.2 ASCII5 review | `feature/005_657ce32-recovery/phase-11-ascii5` |
| 12 ASCII6 recovery | 12.1 ASCII6 results | BCH_SUPER, BCH_5, BCH_4, BCH_3 | 12.2 ASCII6 review | `feature/005_657ce32-recovery/phase-12-ascii6` |
| 13 ASCII7 recovery | 13.1 ASCII7 results | BCH_SUPER, BCH_5, BCH_4, BCH_3 | 13.2 ASCII7 review | `feature/005_657ce32-recovery/phase-13-ascii7` |

The first phase follows the completed product baseline. Each subsequent phase requires the preceding type report, published review, closed milestones and verified incorporation in the experiment branch. Phase branches fork from and return to `feature/005_657ce32-recovery/campaign`. Only the final campaign merge returns experiment outputs to main. These phases carry no release, product edits or changes to the CLI.

## Checkpoints and exit tests

1. Confirm the plan and GitHub phase label, milestones, issues and associations. Start the matching phase branch. The first integer task includes the runner, replay, tests and report generator.
2. For each scheme, verify assignment, source hashes and revision. Each atomic block ties eight outcomes per seed to the same marked pixels. Recompute digests and validate membership on restart. Never count a resumed block twice.
3. Audit every packet. Regenerate every wrong acceptance and compare image hash, raw predictions, metrics and outcome. Publish one task commit per scheme with verified observations, provenance and audit totals. Stop on discrepancies.
4. The last scheme task owns the entire delivery milestone review. Verify disjoint cohorts, the per-family balance and all eight encodings. Publish the per-type report, wrong-ID catalog, summary tables and resume checkpoint. Close the delivery milestone after readback.
5. The single review task verifies the phase from the recorded data, rechecks the controls and task history, publishes its review and refreshes the checkpoint. Phase 13 also verifies cross-type matching and publishes the aggregate report with all policy trade-offs and limitations. Verify closure and the two-parent integration before progressing.

## Analysis

Compare the four rules in [R4](FEATURE-SPEC.md), including partial use of each correction budget. Highlight incorrect acceptances with spare capacity or matching version bits. Report correct IDs lost and wrong IDs caught per quality, including the verified-PNG subset. Keep repeated observations paired by source. Treat report 07 as one separate unmarked baseline. Explain whether the added upper-bit check changes the residual error count beyond the capacity rule.

## File layout

- `tools/recovery/` holds the experiment runner, summarizer, integrity checks, tests and usage instructions, linked from `tools/README.md`. It does not ship in the product wheel.
- `docs/dev/reports/marked_recovery/plan/` owns this protocol, planning reviews, handoff and single checklist. No active product documentation is modified.
- The report root contains one directory per type named exactly as in the table. A scheme subdirectory contains provenance, compressed CSV blocks and audit evidence. A type README and summary tables cover its delivery milestone. A separate review file records phase checks.
- The final report root README links the type reports, case data, combined tables and reproduction instructions. Keep temporary files, model weights, image bytes and worker logs outside the commit. Verify all data checksums and relative links.
