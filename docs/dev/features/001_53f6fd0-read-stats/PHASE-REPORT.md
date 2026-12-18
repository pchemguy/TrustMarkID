# Phase 5 — Read statistics

**Passed.** All 291 tests passed, including 19 live tests. Both readers preserve their ordinary behavior and report all six statistics on request.

Reviewed T-044 through T-049 on `feature/001_53f6fd0-read-stats` from [f5e1ef2f](https://github.com/pchemguy/TrustMarkID/commit/f5e1ef2f9e08c401ccc5069948508f0906d6b6ce) through [52712346](https://github.com/pchemguy/TrustMarkID/commit/52712346468c60aeedee20d62cb2a963c905d4d9) and this task's changes. The [approved plan](https://github.com/pchemguy/TrustMarkID/blob/cbf27ec132c832ebbbded0552f8cb126a8b378a9/docs/dev/FEATURE-PLAN.md) defines the exits.

## Code review

Reviewed score capture, BCH selection, cleanup and the shared classifier through JSON serialization and CLI exit. Both flag positions work. An unsuccessful detection suppresses the scheme and correction evidence. A known scheme can supply correction evidence for an incompatible frame. The check result omits ID fields. Error paths retain their diagnostics. Plain inspection, write verification and removal do not install the hook. Incorporated the accepted behavior into the main brief, architecture, component design, specification, plan and layout. No unresolved finding.

## Verification

The [adapter review](5.1.md) and [installed CLI review](5.2.md) cover all scheme limits, real images and compressed copies. The full pytest run covered 272 offline and 19 live cases, including the earlier integer, text, orientation, JPEG and removal cases. Ruff formatting and lint checks, strict mypy and the empty attachment check passed. The [implementation report](IMPLEMENTATION-REPORT.md) records outcomes, limitations and dispositions. The candidate is ready for integration and verification at the release commit.

Tests ran on Linux with Python 3.12.16. Windows and GPU execution were outside the tested environment. Adobe 0.9.2 decoder state and PyTorch 2.7.1 CPU supplied the observations. The values are diagnostic and uncalibrated.

## TODO

None.

## Next step

Close the review milestone, transfer the checked tasks, archive the accepted documents and integrate the verified campaign before publishing v0.5.0.
