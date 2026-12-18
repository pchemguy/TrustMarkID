# Read statistics preparation

## Identity and request

Campaign `001_53f6fd0` starts from [53f6fd0864d9fa628547bcfba2b19b1a673784f1](https://github.com/pchemguy/TrustMarkID/commit/53f6fd0864d9fa628547bcfba2b19b1a673784f1) on `main`, the verified v0.4.0 release. Preparation uses `design-docs/001_53f6fd0-read-stats` and integrates into `main`. Implementation uses `feature/001_53f6fd0-read-stats` from the verified preparation merge on `main` and returns there. Reserve `docs/dev/features/001_53f6fd0-read-stats/` for reports and historical sources.

The maintainer requested `--stats` on `check` and `read` with mean and tenth-percentile absolute logits, corrected bit count, correction capacity, the minimum absolute scheme logit and ECC utilization. No changes to embedding, removal, payload layout or existing unflagged results are requested.

## Current control

One pass, delegated from feature brief through full delivery by the maintainer's explicit request for an autonomous campaign. This covers the brief, subsequent design and contract decisions, all acceptance checkpoints, package QC, implementation and release. No individual manual signoffs are implied. Preserve earlier phase and task identities. No reset or later pass is planned.

GitHub [milestone 16](https://github.com/pchemguy/TrustMarkID/milestone/16) and issues #53–61 were verified before the branch was created. Phase activation is separate. The requested stop is verified publication of v0.5.0 after integration.

## Decisions

The user specified the five named measurements and ECC utilization. Output placement, missing values, precision and compatibility checks are delegated to this campaign.

The [project](PROJECT.md), [architecture](ARCHITECTURE.md), [component design](DECOMPOSITION.md), [specification](SPEC.md), [plan](PLAN.md), [layout](layout.md) and [tasks](TASKS.md) at the opening commit govern retained behavior. Active changes live alongside these sources. The [documentation checklist](FEATURE_DOCS_TASKS.md) owns the preparation checkoffs.

## Evidence for pass 1

| Stage | Source, decision and review |
| --- | --- |
| FDOCS-001 | Verified the clean v0.4.0 baseline, integrated manual provenance, published branch ancestry, reusable package layout, absence of another active feature and all nine campaign associations. Earlier releases and tasks remain closed. |

## Pending transitions

Next step is FDOCS-002 after verified publication and issue closure. Verify hosted state before proceeding. No unresolved scope decision.
