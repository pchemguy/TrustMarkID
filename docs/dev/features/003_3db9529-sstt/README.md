# Protected scheme selector · campaign 003_3db9529

The [main task list](../../TASKS.md#phase-7--protected-scheme-selector) owns T-055 through T-059. This directory holds archived evidence. See the [phase review](PHASE-REPORT.md) for verification and the [implementation report](IMPLEMENTATION-REPORT.md) for results and limitations.

| Campaign material | Governing design or evidence |
| --- | --- |
| [Brief](FEATURE.md) and [architecture](FEATURE_ARCHITECTURE.md) | [Project](../../PROJECT.md#watermark-constraints-and-limits) and [architecture](../../ARCHITECTURE.md#one-inspection-operation) |
| [Component design](FEATURE_DECOMPOSITION.md) | [Identifier codec](../../DECOMPOSITION.md#identifier-codec) |
| [Specification](FEATURE-SPEC.md) and [review](FEATURE-SPEC-REVIEW-REPORT.md) | [Framing](../../spec/PAYLOAD.md#framing) and [inspection](../../SPEC.md#inspection) |
| [Plan](FEATURE-PLAN.md) and [review](FEATURE-PLAN-REVIEW-REPORT.md) | [Phase 7](../../PLAN.md#phase-7--protected-scheme-selector) and [layout](../../layout.md) |
| [Task evidence](FEATURE-TASKS.md) and [review](FEATURE-TASKS-REVIEW-REPORT.md) | [Protected prefix](7.1.md) and [command behavior](7.2.md) |
| [Decisions](FEATURE_PREPARATION.md), [checklist](FEATURE_DOCS_TASKS.md) and [package review](FEATURE-QC-REPORT.md) | [Preparation milestone](https://github.com/pchemguy/TrustMarkID/milestone/24) and [reviewed inputs](https://github.com/pchemguy/TrustMarkID/tree/9e5c9f453de7a65bfd1bb0e8edabe616dfa97dbf/docs/dev) |

## Verification

[Implementation evidence](https://github.com/pchemguy/TrustMarkID/tree/a47077646ca2cdb0502e308a06fb3fcfcd2ea3b4/docs/dev) identifies the reviewed files. The delivery milestones cover [prefix verification](https://github.com/pchemguy/TrustMarkID/milestone/25) and [commands](https://github.com/pchemguy/TrustMarkID/milestone/26). The [phase review](https://github.com/pchemguy/TrustMarkID/milestone/27) covers both.

| Task | Scope | Verified commit |
| --- | --- | --- |
| [T-055](https://github.com/pchemguy/TrustMarkID/issues/91) | Encode and validate the protected scheme and type codes | [72f46a73](https://github.com/pchemguy/TrustMarkID/commit/72f46a731238c3825270c9b37e98faf09d737834) |
| [T-056](https://github.com/pchemguy/TrustMarkID/issues/92) | Verify the complete selector and type matrix | [6a69cbb4](https://github.com/pchemguy/TrustMarkID/commit/6a69cbb402700f3fae2fa864fa2bf49a6225228b) |
| [T-057](https://github.com/pchemguy/TrustMarkID/issues/93) | Test scheme mismatches through readers and writers | [a96ea557](https://github.com/pchemguy/TrustMarkID/commit/a96ea557d2c1a229207a8a281326201d3882c2a4) |
| [T-058](https://github.com/pchemguy/TrustMarkID/issues/94) | Verify the installed format and document the command results | [5fc35f2f](https://github.com/pchemguy/TrustMarkID/commit/5fc35f2f5684a0a572d869eeae29c27ab429d209) |
| [T-059](https://github.com/pchemguy/TrustMarkID/issues/95) | Review, test and report phase 7 | [a4707764](https://github.com/pchemguy/TrustMarkID/commit/a47077646ca2cdb0502e308a06fb3fcfcd2ea3b4) |
