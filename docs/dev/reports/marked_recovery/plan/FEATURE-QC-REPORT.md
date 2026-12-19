# Recovery experiment readiness

**Ready for the five measurement phases after publication and tracking checks.** Reviewed the [study question](FEATURE.md), [paired design](FEATURE_ARCHITECTURE.md), [measurement boundaries](FEATURE_DECOMPOSITION.md), [protocol](FEATURE-SPEC.md), [plan](FEATURE-PLAN.md), [task list](FEATURE-TASKS.md) and [decision record](FEATURE_PREPARATION.md) at [d829e53](https://github.com/pchemguy/TrustMarkID/commit/d829e5397c991c42f20b97def2e11e814918b930).

| Check | Evidence |
| --- | --- |
| Population and assignment | Read 10,240 distinct seed and PNG hash pairs, four families of 2,560. Per-family quarters give 640 samples per text type and scheme. The two integer widths need no unsupported schemes. |
| Paired comparisons | R1 and R2 reuse source pixels and scheme assignment across text types. Every encoding starts at the marked pixels. |
| Ground truth and decisions | R3 and R4 preserve wrong valid IDs even when the selector matches. Error counts against the original are separate from the distance to a recovered codeword. PNG conditioning is explicit. |
| Reproducibility | R5 assigns ten blocks per cell, per-run provenance, replay and wrong-case regeneration. The five type reports and combined report have explicit owners. |
| Delivery and scope | Verified links, references, phase branches, 14 cell tasks, five review tasks, ten milestones and dependency order. The [protocol review](FEATURE-SPEC-REVIEW-REPORT.md), [strategy review](FEATURE-PLAN-REVIEW-REPORT.md) and [task review](FEATURE-TASKS-REVIEW-REPORT.md) agree. The report folder and development tools remain separate from the CLI and its design documents. |

These are readiness checks only. Live measurements, block audits and conclusions belong to the experiment tasks. No unresolved planning blocker.
