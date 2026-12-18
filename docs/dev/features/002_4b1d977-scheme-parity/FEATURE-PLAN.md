# Scheme parity delivery

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-6--ecc-scheme-parity) alone controls product tasks.

## Phase 6 — ECC scheme parity

The [framing contract](FEATURE-SPEC.md#protected-prefix) governs the protected prefix. The outcome is a consistent check on the scheme for every path that supplies or consumes a protected identifier.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **6.1 · Protected frames** | Verify exact encoder bits and independent decoder vectors with all four schemes and five data types. Check size boundaries, parity flips, malformed fields, reserved codes, end bits, maximum text lengths, and unaltered data offsets. |
| **6.2 · Command behavior** | Verify compatible and incompatible reads, ordinary and measured output, saved-copy verification and removal. Exercise a real model P mark with invalid parity and a valid independently checked identifier. Validate the installed CLI, examples, metadata and source release policy. |
| **6.3 · Phase review** | Check the combined implementation and current documentation against the full contract, run the regression suite and verify package readiness. Record findings and their disposition before integration. |

Two implementation tasks per delivery milestone cover construction and validation, then command semantics and real installed behavior. Review each milestone in its final task. A dedicated phase review checks both together. Follow the [review and release procedure](../../PLAN.md#review-and-release).
