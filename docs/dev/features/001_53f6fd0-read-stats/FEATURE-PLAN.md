# Read statistics delivery

> Historical source from [campaign 001_53f6fd0](README.md).

## Phase 5 — Read statistics

Build on v0.4.0. Release `v0.5.0` adds optional `--stats` to `check` and `read`. Both commands must describe the same classification and preserve their default interface. The payload, weights and writer behavior remain unchanged.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **5.1 · Decoder measurements** | Verify the six [statistics fields](FEATURE-SPEC.md#statistics-fields) on independent score vectors and real model P reads. Observe exactly one inference. Test correction counts across all four schemes, unknown and absent detections, malformed captures, repeated calls and hook cleanup. Confirm ordinary decoding still works without instrumentation. |
| **5.2 · Installed command results** | Use the shared classifier to deliver the [JSON record](FEATURE-SPEC.md#read-statistics) from both commands. Compare default and flagged output, status, privacy, escaping and diagnostics. Install the candidate outside the checkout and check both formats, the documentation and a compressed copy. |
| **5.3 · Phase review** | Reconcile the six measurements and both commands with the accepted contracts. Verify regressions, incorporation into the main project documents, the package archive and release readiness. Record the phase results and aggregate any outstanding findings. |

The adapter measurement must be verified before either CLI command consumes it. Use independent packet errors and raw observations to distinguish actual corrections from unused capacity. Never use fixed model scores as cross-platform acceptance thresholds. Follow the [release procedure](../../PLAN.md#review-and-release) for a source-only release.
