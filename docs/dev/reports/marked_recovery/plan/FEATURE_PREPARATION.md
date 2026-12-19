# Recovery experiment preparation

Campaign `005_657ce32` starts at [main 657ce32](https://github.com/pchemguy/TrustMarkID/commit/657ce3241163dd647fc9f8308ca4c1315d511a21). The maintainer requests autonomous planning, execution, verification, five per-type reports and final analysis, covering all checkpoints through publication. One strict pass. No product integration, version change, release, or tag. The selected matrix has 409,600 reads. Each text type uses the same 2,560 sources per scheme. The experiment reuses the source set from [the unmarked study](../../synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/README.md).

## Ownership

[Preparation checklist](FEATURE_DOCS_TASKS.md) and [milestone 32](https://github.com/pchemguy/TrustMarkID/milestone/32) cover nine ordered planning tasks. [Handoff](HANDOFF.md) identifies the execution boundary. The experiment retains its own design, checks and task checklist here. No checkboxes, behavior, or guidance transfer to the product documents. The maintainer delegates design decisions within the confirmed workload, including QC, integration of the standalone reports and phase transitions.

Preparation uses `design-docs/005_657ce32-recovery` from and into `main`. Delivery uses `feature/005_657ce32-recovery/campaign` from the verified planning merge. Each child branch under `feature/005_657ce32-recovery/` starts at the campaign tip and merges back after review. The final report and experiment tools return to `main` together. All integrations preserve both parents.

The [project](../../../PROJECT.md), [architecture](../../../ARCHITECTURE.md), [components](../../../DECOMPOSITION.md), [specification](../../../SPEC.md), [payload](../../../spec/PAYLOAD.md), [plan](../../../PLAN.md), [layout](../../../layout.md), [tasks](../../../TASKS.md) and [preparation evidence](../../../DOCS_PREPARATION.md) remain the accepted product baseline. Experiment phase and task numbers start after Phase 8 and T-064. [Report 06](../../synthetic_false_positives/2026-12-19-06-marked-recovery/README.md) informs the analysis. Its measurements do not enter the new sample.

## Decisions and evidence

### FDOCS-001 · [#110](https://github.com/pchemguy/TrustMarkID/issues/110)

Verified clean published main, the integrated predecessor branches and the closed Phase 8 milestone. The preparation milestone and all nine unique task markers and native associations passed readback before the first branch write. Reuse repository provenance and model controls. Keep this campaign and its handoff under the experiment report directory.

### FDOCS-002 · [#111](https://github.com/pchemguy/TrustMarkID/issues/111)

Accepted the brief under the confirmed 409,600-read scope. The same control pixels support paired comparisons. Separate the cost of filtering valid reads from undetected or incompatible results. Verification and publication are included.

Reviewed Git blobs [FEATURE.md](FEATURE.md) 0b9faaf5ed.

### FDOCS-003 · [#112](https://github.com/pchemguy/TrustMarkID/issues/112)

Accepted a balanced family-stratified design with identical cross-type text assignments. Verified the four integer and text capacity constraints against the payload contract and the archived PNG hashes. The model and CLI architecture is reused unchanged.

Reviewed Git blobs [FEATURE_ARCHITECTURE.md](FEATURE_ARCHITECTURE.md) 8c359c5526.

### FDOCS-004 · [#113](https://github.com/pchemguy/TrustMarkID/issues/113)

Accepted the independent replay and per-block evidence boundaries. Checked the model hook, inspection result, unpack errors and raw packet interfaces. Each embedding starts from unmarked pixels. Reports never infer correctness from acceptance or correction distance.

Reviewed Git blobs [FEATURE_DECOMPOSITION.md](FEATURE_DECOMPOSITION.md) c9a22c2076.

### FDOCS-005 · [#114](https://github.com/pchemguy/TrustMarkID/issues/114)

Accepted R1–R5 and protocol QC. Fixed maximum fitting text lengths, extended the series to quality 15 and separated the three version checks. The original and recovered references share only their 96-position comparison range.

Reviewed Git blobs [FEATURE-SPEC.md](FEATURE-SPEC.md) 3b25808408 · [FEATURE-SPEC-REVIEW-REPORT.md](FEATURE-SPEC-REVIEW-REPORT.md) 75ebd71819.

### FDOCS-006 · [#115](https://github.com/pchemguy/TrustMarkID/issues/115)

Accepted the five-phase delivery strategy after checking the source, scheme and encoding products. Retain ten local block checkpoints per cell and a verified remote checkpoint per scheme. Assign the complete analysis to the last phase review.

Reviewed Git blobs [FEATURE-PLAN.md](FEATURE-PLAN.md) 69de8c1d74 · [FEATURE-PLAN-REVIEW-REPORT.md](FEATURE-PLAN-REVIEW-REPORT.md) 04d95100cf.

### FDOCS-007 · [#116](https://github.com/pchemguy/TrustMarkID/issues/116)

Accepted layout in the experiment plan. The tool and report roots are disjoint from package inputs and the product task hierarchy. The top-level product handoff remains unchanged.

Reviewed Git blobs [FEATURE-PLAN.md](FEATURE-PLAN.md) f71b203c66 · [FEATURE-PLAN-REVIEW-REPORT.md](FEATURE-PLAN-REVIEW-REPORT.md) 1e889b4515.

### FDOCS-008 · [#117](https://github.com/pchemguy/TrustMarkID/issues/117)

Accepted 19 ordered tasks with 14 independent measurement boundaries. Confirmed unique numbering, folded type-level reviews and a single final analysis owner. Full autonomous scope includes package QC and all five phases.

Reviewed Git blobs [FEATURE-TASKS.md](FEATURE-TASKS.md) 2c66c18fe7 · [FEATURE-TASKS-REVIEW-REPORT.md](FEATURE-TASKS-REVIEW-REPORT.md) fe1952486e.

### FDOCS-009 · [#118](https://github.com/pchemguy/TrustMarkID/issues/118)

The complete package passes review against the confirmed matrix and published inputs. Preparation integration, milestone closure and per-phase activation are separate verified transitions.

Reviewed Git blobs [FEATURE-QC-REPORT.md](FEATURE-QC-REPORT.md) be9e848037.
