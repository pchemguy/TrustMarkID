# ECC scheme parity · campaign 002_4b1d977

The [main task list](../../TASKS.md#phase-6--ecc-scheme-parity) owns T-050 through T-054. This directory holds archived evidence. See the [phase review](PHASE-REPORT.md) for verification and the [implementation report](IMPLEMENTATION-REPORT.md) for results and limitations.

| Campaign material | Governing design or evidence |
| --- | --- |
| [Brief](FEATURE.md) | [Project](../../PROJECT.md#watermark-constraints-and-limits) and [architecture](../../ARCHITECTURE.md#one-inspection-operation) |
| [Component design](FEATURE_DECOMPOSITION.md) | [Identifier codec](../../DECOMPOSITION.md#identifier-codec) |
| [Specification](FEATURE-SPEC.md) and [review](FEATURE-SPEC-REVIEW-REPORT.md) | [Framing](../../spec/PAYLOAD.md#framing) and [inspection](../../SPEC.md#inspection) |
| [Plan](FEATURE-PLAN.md) and [review](FEATURE-PLAN-REVIEW-REPORT.md) | [Phase 6](../../PLAN.md#phase-6--ecc-scheme-parity) and [layout](../../layout.md) |
| [Task evidence](FEATURE-TASKS.md) and [review](FEATURE-TASKS-REVIEW-REPORT.md) | [Protected frames](6.1.md) and [command behavior](6.2.md) |
| [Decisions](FEATURE_PREPARATION.md), [checklist](FEATURE_DOCS_TASKS.md) and [package review](FEATURE-QC-REPORT.md) | [Preparation milestone](https://github.com/pchemguy/TrustMarkID/milestone/20) and [reviewed inputs](https://github.com/pchemguy/TrustMarkID/tree/7909ec7fbc34b5900823c26f01035e1a29c06fd1/docs/dev) |

## Verification

[Implementation evidence](https://github.com/pchemguy/TrustMarkID/tree/b0cb6778f29aa46acc4aeabe3f833273e1fd5afe/docs/dev) identifies the reviewed files. The delivery milestones cover [protected frames](https://github.com/pchemguy/TrustMarkID/milestone/21) and [commands](https://github.com/pchemguy/TrustMarkID/milestone/22). The [phase review](https://github.com/pchemguy/TrustMarkID/milestone/23) covers both.

| Task | Scope | Verified commit |
| --- | --- | --- |
| [T-050](https://github.com/pchemguy/TrustMarkID/issues/77) | Encode and validate the protected scheme parity bit | [aedb5c1b](https://github.com/pchemguy/TrustMarkID/commit/aedb5c1b0c9d6c53a477f15086563049e518f2c7) |
| [T-051](https://github.com/pchemguy/TrustMarkID/issues/78) | Exercise independent scheme and parity vectors | [1c8b6c6d](https://github.com/pchemguy/TrustMarkID/commit/1c8b6c6d8c92249b01afbf01b39ef89d5c537eac) |
| [T-052](https://github.com/pchemguy/TrustMarkID/issues/79) | Verify reader and writer parity outcomes | [dea5ebd7](https://github.com/pchemguy/TrustMarkID/commit/dea5ebd75802be6a08b8ec00395684b1048bd208) |
| [T-053](https://github.com/pchemguy/TrustMarkID/issues/80) | Validate installed parity behavior and document the format | [68646ef1](https://github.com/pchemguy/TrustMarkID/commit/68646ef1c8afec7ed523c55a37383072d9b2d7d9) |
| [T-054](https://github.com/pchemguy/TrustMarkID/issues/81) | Review, test and report phase 6 | [b0cb6778](https://github.com/pchemguy/TrustMarkID/commit/b0cb6778f29aa46acc4aeabe3f833273e1fd5afe) |
