# Inspection statistics tasks

> Historical source from [campaign 001_53f6fd0](README.md). This checklist is a snapshot. Only the [main task list](../../TASKS.md#phase-5--read-statistics) owns the delivered tasks.

The [delivery plan](FEATURE-PLAN.md) defines exits. Apply the [review and release requirements](../../TASKS.md#completion-criteria). Keep test inputs and weights outside the source tree except for existing fixtures.

## Phase 5 — Read statistics

- [x] Phase 5 — Read statistics
    - [x] Milestone 5.1 — Decoder measurements
        - [x] T-044 — Compute signal and correction statistics

            _Requires T-043._ Implement the immutable measurements in `model_p.py`. Use `test_model_p.py` to verify the [six fields](FEATURE-SPEC.md#statistics-fields) against independent vectors. Cover signed inputs, the final two scheme bits, interpolated percentile, zero and full correction use and malformed data.
        - [x] T-045 — Observe one real model P decode

            _Requires T-044._ Capture the raw scores and selected BCH result in `ModelP.decode_with_stats`. Verify all four scheme limits with controlled data and parity errors, negative and unknown results, missing internals and cleanup. Exercise the real decoder with `test_live.py`. Review the adapter and ordinary path and commit [5.1.md](5.1.md) and the handoff.
    - [x] Milestone 5.2 — Installed command results
        - [x] T-046 — Share classification between plain and measured reads

            _Requires T-045._ Implement `inspect_with_stats` in `operations.py` and verify the [component contracts](FEATURE_DECOMPOSITION.md#read-statistics) in `test_operations.py`. Check flag precedence, incompatible frames with known and unknown schemes, typed matches, one model and cleanup on failure. Preserve saved-copy inspection.
        - [x] T-047 — Report statistics from check and read

            _Requires T-046._ Expose `--stats` in `cli.py` and help. In `test_cli.py` compare both [result shapes](FEATURE-SPEC.md#read-statistics), all statuses and streams, escaping, large integers and option placement. Reject the option on writers. Recheck ordinary output.
        - [x] T-048 — Verify installed statistics on saved images

            _Requires T-047._ Prepare the `v0.5.0` candidate and document the six fields. Verify help and diagnostics in `test_install.py` and compare measured and ordinary reads of real PNG and JPEG samples in `test_live.py`. Include a compressed copy, distinguish a negative from zero corrections and exercise an isolated install. Review both commands and commit [5.2.md](5.2.md) and the handoff.
    - [x] Milestone 5.3 — Phase review
        - [x] T-049 — Review, test and report phase 5

            _Requires T-045, T-048._ After both delivery milestones close, review the [phase exits](FEATURE-PLAN.md#phase-5--read-statistics). Recheck the entire CLI, all six fields, default behavior and release readiness. Incorporate the accepted feature into the current documents, reconcile the task owners and retain the feature sources as history. Commit [PHASE-REPORT.md](PHASE-REPORT.md), [IMPLEMENTATION-REPORT.md](IMPLEMENTATION-REPORT.md) and the handoff.
