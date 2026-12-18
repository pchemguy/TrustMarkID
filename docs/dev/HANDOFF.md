# TrustMarkID handoff

## Phase 3 integration

Reviewed the format allowlist, EXIF transpose, RGB conversion, exclusive writer and the use of the detected scheme after compression. The two milestone reviews confirmed that the saved-file comparison applies equally to both formats. No blocking findings. See the [phase report](reports/phases/3/PHASE-REPORT.md) and [task list](TASKS.md). All phase 3 milestones and issues have closed. The working branch `phase/3-jpeg` returns to its creation parent `main`. No parent workflow is suspended.

The merge parents are [cffdb0b2](https://github.com/pchemguy/TrustMarkID/commit/cffdb0b2e09262a7a700189ec915587c156ce58f) on `main` and the reviewed phase tip [099587fa](https://github.com/pchemguy/TrustMarkID/commit/099587fa28e3929200f2266c43ab99f993cd936a). Only the handoff differs from the reviewed phase tree.

## Release and continuation

The maintainer requested [all four phases](PLAN.md), through publication of `v0.4.0`. Verify the published merge, the release commit, installed package, tag and [v0.3.0 release](https://github.com/pchemguy/TrustMarkID/releases/tag/v0.3.0). These actions follow this checkpoint. Read Git and GitHub before retrying any pending step.

After publication, branch from the verified release on `main` for phase 4. Verify its GitHub label, milestones and issue associations before task work.
