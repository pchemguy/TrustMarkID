# ECC scheme parity tasks

**Archived checklist.** Only the [main task list](../../TASKS.md#phase-6--ecc-scheme-parity) controls task selection and status. See [verification evidence](README.md).

Apply the [delivery plan](FEATURE-PLAN.md) and [completion criteria](../../TASKS.md#completion-criteria). Test expected bits with independent values. Keep weights and temporary image copies outside the source tree.

## Phase 6 — ECC scheme parity

- [x] Phase 6 — ECC scheme parity
    - [x] Milestone 6.1 — Protected frames
        - [x] T-050 — Encode and validate the protected scheme parity bit

            _Requires T-049._ Implement the [protected prefix](FEATURE-SPEC.md#protected-prefix) in `codec.py`. Check the three-bit codes and selector map, count the prefix before choosing the scheme, and validate parity on read. Verify fixed integer and text vectors, widths, limits and padding in `test_codec.py` and `fixtures/integers.json`.
        - [x] T-051 — Exercise independent scheme and parity vectors

            _Requires T-050._ Test positive and inverted parity for all schemes and supported type widths. Check reserved codes, selector pairs and error boundaries independently of the implementation. Review the codec, run regressions and commit [6.1.md](6.1.md) with the handoff.
    - [x] Milestone 6.2 — Command behavior
        - [x] T-052 — Verify reader and writer parity outcomes

            _Requires T-051._ Check the [classification contract](FEATURE-SPEC.md#classification) through `test_operations.py` and `test_cli.py`. Cover ordinary and measured commands, privacy, the detected scheme, failure precedence and saved-copy outcomes for both writers. Repair any defects in the responsible layer.
        - [x] T-053 — Validate installed parity behavior and document the format

            _Requires T-052._ Exercise model P on a parity mismatch and valid marks with the installed CLI in `test_live.py`. Check preview and readback, exact frames and image retention. Keep fixtures, README, version metadata and release notes consistent with the binary format. Install the source candidate, review both readers and writers and commit [6.2.md](6.2.md) with the handoff.
    - [x] Milestone 6.3 — Phase review
        - [x] T-054 — Review, test and report phase 6

            _Requires T-051, T-053._ After the delivery milestones close, review all [phase exits](FEATURE-PLAN.md#phase-6--ecc-scheme-parity). Incorporate the current design, run full regressions, check examples and release readiness, record dispositions and commit [PHASE-REPORT.md](PHASE-REPORT.md), [IMPLEMENTATION-REPORT.md](IMPLEMENTATION-REPORT.md) and the handoff.
