# Read statistics preparation

> Historical source from [campaign 001_53f6fd0](README.md). The [published preparation merge](https://github.com/pchemguy/TrustMarkID/commit/cbf27ec132c832ebbbded0552f8cb126a8b378a9) and closed milestone 16 supersede the pending steps below.

## Identity and request

Campaign `001_53f6fd0` starts from [53f6fd0864d9fa628547bcfba2b19b1a673784f1](https://github.com/pchemguy/TrustMarkID/commit/53f6fd0864d9fa628547bcfba2b19b1a673784f1) on `main`, the verified v0.4.0 release. Preparation uses `design-docs/001_53f6fd0-read-stats` and integrates into `main`. Implementation uses `feature/001_53f6fd0-read-stats` from the verified preparation merge on `main` and returns there. Reserve `docs/dev/features/001_53f6fd0-read-stats/` for reports and historical sources.

The maintainer requested `--stats` on `check` and `read` with mean and tenth-percentile absolute logits, corrected bit count, correction capacity, the minimum absolute scheme logit and ECC utilization. No changes to embedding, removal, payload layout or existing unflagged results are requested.

## Current control

One pass, delegated from feature brief through full delivery by the maintainer's explicit request for an autonomous campaign. This covers the brief, subsequent design and contract decisions, all acceptance checkpoints, package QC, implementation and release. No individual manual signoffs are implied. Preserve earlier phase and task identities. No reset or later pass is planned.

GitHub [milestone 16](https://github.com/pchemguy/TrustMarkID/milestone/16) and issues #53–61 were verified before the branch was created. Phase activation is separate. The requested stop is verified publication of v0.5.0 after integration.

## Decisions

The brief fixes an opt-in JSON record and preserves unflagged behavior. The agent selected a single stdout object for scripting, raw signal magnitudes for one inference and a ratio for ECC utilization. Absence of a successful BCH read cannot justify a zero correction count. The three signal measurements remain useful even then.

The [project](../../PROJECT.md), [architecture](../../ARCHITECTURE.md), [component design](../../DECOMPOSITION.md), [specification](../../SPEC.md), [plan](../../PLAN.md), [layout](../../layout.md) and [tasks](../../TASKS.md) at the opening commit govern retained behavior. Active changes live alongside these sources. The [documentation checklist](FEATURE_DOCS_TASKS.md) owns the preparation checkoffs.

## Evidence for pass 1

| Stage | Source, decision and review |
| --- | --- |
| FDOCS-001 | Verified the clean v0.4.0 baseline, integrated manual provenance, published branch ancestry, reusable package layout, absence of another active feature and all nine campaign associations. Earlier releases and tasks remain closed. |
| FDOCS-002 | [FEATURE](FEATURE.md) `39a236e2f9721132aa68bc9bbb8a648987fd353f`. Accepted under the delegated scope. Both readers need signal and correction measurements without an extra decode or changes to the writer. A classification must not expose an identifier. |
| FDOCS-003 | [ARCHITECTURE](../../ARCHITECTURE.md) `a4cee17d0bf6b997b8752eb02003f40cd309fbd4`. Reuse the main architecture at the pinned baseline. The single-process CLI, shared classifier and model adapter already isolate inference from presentation. A scoped observation of one decode changes no dependency direction, filesystem operation or deployment boundary. |
| FDOCS-004 | [FEATURE_DECOMPOSITION](FEATURE_DECOMPOSITION.md) `a188796708ccc43d0e69c2877d128523e011cdf9`. Accepted under the delegation. The typed record, lifetime, ownership and two internal interfaces are defined inline. Existing adapter and application consumers retain their signatures. No separate API artifact is needed. |
| FDOCS-005 | [FEATURE-SPEC](FEATURE-SPEC.md) `3aef4d55ebec1688eed8232fa08117e811bdf7f6`, [FEATURE-SPEC-REVIEW-REPORT](FEATURE-SPEC-REVIEW-REPORT.md) `e60c4561c91aab84658357da8d9033ff9f13fb31`. The delegated contract is inline. Its JSON record, classification, limits, missing-value rules and exits passed the specification review. |
| FDOCS-006 | [FEATURE-PLAN](FEATURE-PLAN.md) `80de3dc9eff389e139411fc80e603d699909ce98`, [FEATURE-PLAN-REVIEW-REPORT](FEATURE-PLAN-REVIEW-REPORT.md) `8db8e2581abaab805c4757959774541b0f9139af`. Accepted the delegated strategy. A single release follows two delivery milestones and a separate cross-component review, preserving the earlier tasks. |
| FDOCS-007 | [layout](../../layout.md) `e626331c5454354672a37ca3b9f3aeed6affee08`, [FEATURE-PLAN-REVIEW-REPORT](FEATURE-PLAN-REVIEW-REPORT.md) `498e027327393c33c2587a050415b385cab76775`. The established package and test allocation passes combined review. Reuse it and refresh names in the canonical layout at incorporation. |
| FDOCS-008 | [FEATURE-TASKS](FEATURE-TASKS.md) `3f7d2d98440f6fa0fa30afbf990f1f387af7f7fa`, [FEATURE-TASKS-REVIEW-REPORT](FEATURE-TASKS-REVIEW-REPORT.md) `c8eeae43b8f5c949cfcd8520c48f8ee4dfda4817`. Six unique product tasks and two folded milestone reviews passed the delegated review. The requested full campaign includes the next package gate and execution. |
| FDOCS-009 | [FEATURE-QC-REPORT](FEATURE-QC-REPORT.md) `dc2012029cdea72e4a01bffff46996bb4fc57a83`. Passed whole-package QC against the eight published stages and accepted baseline. Publish and verify the two-parent merge, then close the preparation milestone. |

## Pending transitions

Package QC passed. Verify this commit and all nine issue closures, integrate the preparation branch into main and close the milestone after publication. Then activate phase 5. Verify hosted state before proceeding. No unresolved scope decision.
