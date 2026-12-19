# BCH validation preparation

**Campaign evidence.** The [archive index](README.md) identifies the current owners.

## Identity and decision authority

Campaign `004_99bf92a` starts at [main](https://github.com/pchemguy/TrustMarkID/commit/99bf92a8a36b54e59b622410a20622e19e479570). Preparation uses `design-docs/004_99bf92a-bch-validation`. Implementation uses `feature/004_99bf92a-bch-validation` from the verified documentation merge. Both integrate into `main`. The maintainer delegates the entire feature from brief to full implementation and release in one autonomous pass (`autodoc/onepass`). Strict scope applies. This preapproval covers all proposal checkpoints. Verification, issue reconciliation and integration remain separate requirements.

## Controls

[Preparation tasks](FEATURE_DOCS_TASKS.md) own the nine preparation checkboxes. [Milestone 28](https://github.com/pchemguy/TrustMarkID/milestone/28) tracks issues #96 through #104. [Handoff](../../HANDOFF.md) controls resumption. Main inputs are the [brief](../../PROJECT.md), [architecture](../../ARCHITECTURE.md), [components](../../DECOMPOSITION.md), [specification](../../SPEC.md), [format](../../spec/PAYLOAD.md), [plan](../../PLAN.md), [layout](../../layout.md) and [tasks](../../TASKS.md). The [BCH replay](../../reports/synthetic_false_positives/2026-12-19-03-bch-validation/README.md) supplies the regression evidence.

## Decisions and checks

### FDOCS-001 · [#96](https://github.com/pchemguy/TrustMarkID/issues/96)

Verified clean main, the published replay, v0.7.0 and completed predecessor work. Read back the unique preparation milestone and all nine issue identities and associations. Retain repository provenance controls. Preparation owns the feature proposals only. Phase 8 requires separate activation.

### FDOCS-002 · [#97](https://github.com/pchemguy/TrustMarkID/issues/97)

Accepted under the delegated brief decision. The archived replay establishes observable false positives and separates the upstream decoder from the wrapper. The tested Git pin and explicit branch experiments meet both reproducibility and upstream access needs.

Reviewed [FEATURE.md](FEATURE.md) `2941879a1d`.

### FDOCS-003 · [#98](https://github.com/pchemguy/TrustMarkID/issues/98)

Accepted the adapter and development boundaries after checking ModelP, inspection, CLI serialization and the upstream data layer. The isolated encoder preserves correction state and excludes image writes.

Reviewed [FEATURE_ARCHITECTURE.md](FEATURE_ARCHITECTURE.md) `a195db2d25`.

### FDOCS-004 · [#99](https://github.com/pchemguy/TrustMarkID/issues/99)

Accepted the component contracts. Checked each producer, consumer and failure boundary against the format specification. The nullable scalar fits the existing immutable read model and JSON contract.

Reviewed [FEATURE_DECOMPOSITION.md](FEATURE_DECOMPOSITION.md) `9f076c8ac0`.

### FDOCS-005 · [#100](https://github.com/pchemguy/TrustMarkID/issues/100)

Accepted the specification and passing review under delegated authority. Checked the seven-field JSON shape, nulls, unbounded-by-capacity distance, error precedence and reproducibility requirements against Adobe and the existing command contract.

Reviewed [FEATURE-SPEC.md](FEATURE-SPEC.md) `bcea2ff283`, [FEATURE-SPEC-REVIEW-REPORT.md](FEATURE-SPEC-REVIEW-REPORT.md) `12f6d73ba8`.

### FDOCS-006 · [#101](https://github.com/pchemguy/TrustMarkID/issues/101)

Accepted one bounded Phase 8 with sequential dependency and inspection milestones and a final review. Checked prerequisite, acceptance and release order against the campaign authorization and Phase 7 exit.

Reviewed [FEATURE-PLAN.md](FEATURE-PLAN.md) `ae8ca03000`, [FEATURE-PLAN-REVIEW-REPORT.md](FEATURE-PLAN-REVIEW-REPORT.md) `29324b1380`.

### FDOCS-007 · [#102](https://github.com/pchemguy/TrustMarkID/issues/102)

Accepted existing layout with explicit placement of the provenance tool and the packet comparison. Combined review covers both consumers, packaging boundaries and the campaign archive.

Reviewed [FEATURE-PLAN.md](FEATURE-PLAN.md) `c45e7da11d`, [FEATURE-PLAN-REVIEW-REPORT.md](FEATURE-PLAN-REVIEW-REPORT.md) `a7cf64ac69`.

### FDOCS-008 · [#103](https://github.com/pchemguy/TrustMarkID/issues/103)

Accepted the task inventory after confirming ID uniqueness, dependency order and ownership. Checked both milestone reviews and the sole phase review against the accepted delivery exits.

Reviewed [FEATURE-TASKS.md](FEATURE-TASKS.md) `30d6739a6c`, [FEATURE-TASKS-REVIEW-REPORT.md](FEATURE-TASKS-REVIEW-REPORT.md) `18c2a4c78c`.

### FDOCS-009 · [#104](https://github.com/pchemguy/TrustMarkID/issues/104)

Package review passed. Verified scope, links, issue and document provenance, preparation order and all five pending implementation tasks. Publication, integration and phase readiness are independent checks.

Reviewed [FEATURE-QC-REPORT.md](FEATURE-QC-REPORT.md) `1a211902fe`.

## Integration

All nine decisions are represented in the [preparation merge](https://github.com/pchemguy/TrustMarkID/commit/7d34853b451e2dcd74943fdf6a46aed680e4ecc0). Blob identifiers below each decision refer to that reviewed tree. The [archive index](README.md) maps each decision to its main owner.
