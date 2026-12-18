# Protected selector tasks

**Archived checklist.** Only the [main task list](../../TASKS.md#phase-7--protected-scheme-selector) controls task selection and status. See [verification evidence](README.md).

Use the [plan](FEATURE-PLAN.md) and [completion criteria](../../TASKS.md#completion-criteria). Test the documented frames independently of the encoder.

## Phase 7 — Protected scheme selector

- [x] Phase 7 — Protected scheme selector
    - [x] Milestone 7.1 — Protected prefix
        - [x] T-055 — Encode and validate the protected scheme and type codes

            _Requires T-054._ Implement the [protected prefix](FEATURE-SPEC.md#protected-prefix) in `codec.py` with distinct typed integers. Use independently specified frame expectations and the exact detected width. Align the format-dependent tests and fixtures, including the two `007` images. Check raw Adobe payloads, the integer boundaries and offline regressions.
        - [x] T-056 — Verify the complete selector and type matrix

            _Requires T-055._ Exercise all matching and nonmatching selectors, invalid integer widths, high-bit errors and text field boundaries in `test_codec.py`. Review both directions and the fixtures. Record the review and checks in [7.1.md](7.1.md) and the handoff.
    - [x] Milestone 7.2 — Inspection and saved copies
        - [x] T-057 — Test scheme mismatches through readers and writers

            _Requires T-056._ Verify [the classification rules](FEATURE-SPEC.md#classification) through the CLI and operation tests. Check both selector bits flipping, measured and plain results, negative detection, ID suppression, saved-copy rejection and retention. Resolve any failure in its owning layer.
        - [x] T-058 — Verify the installed format and document the command results

            _Requires T-057._ Use live model P and a clean installation to check valid and mismatched frames, JPEG readback and the command examples. Verify the README tables, candidate metadata, notes and source-only inventory. Commit the [command review](7.2.md) and handoff.
    - [x] Milestone 7.3 — Phase review
        - [x] T-059 — Review, test and report phase 7

            _Requires T-056, T-058._ Review all [phase outcomes](FEATURE-PLAN.md#phase-7--protected-scheme-selector) after the delivery milestones close. Reconcile the design and examples, verify packaging and run the full suite. Commit [PHASE-REPORT.md](PHASE-REPORT.md), [IMPLEMENTATION-REPORT.md](IMPLEMENTATION-REPORT.md) and the handoff.
