# BCH validation implementation tasks

[Plan and exits](FEATURE-PLAN.md) · [Specification](FEATURE-SPEC.md) · [Preparation](FEATURE_PREPARATION.md)

## Phase 8 — BCH validation

- [ ] Phase 8 — BCH validation
    - [x] Milestone 8.1 — Adobe dependency
        - [x] T-060 — Pin Adobe TrustMark and record experiment revisions

            _Requires T-059._ Declare the tested Adobe Git revision and subdirectory, enable building the direct requirement, and add the experiment record utility. Test wheel metadata, full Git identity, rejection of ambiguous sources, side effects and script status. Document installation and experiment usage.
        - [x] T-061 — Verify corrected BCH decoding and review provenance

            _Requires T-060._ Exercise known false detections from the replay and valid controls with the real decoder. Verify recorded metadata against an actual Git install and inspect packaging and tool boundaries. Review the dependency and commit 8.1.md with the handoff.
    - [x] Milestone 8.2 — Re-encoding distance
        - [x] T-062 — Measure and expose the protected re-encoding distance

            _Requires T-061._ Implement the nullable distance in the model adapter and both measured commands. Test exact protected positions, all schemes, a disagreement, exclusions, malformed references, hook lifetime, unknown and incompatible packets, plain calls and command output. Retain the existing correction accounting.
        - [x] T-063 — Verify the installed statistics and document interpretation

            _Requires T-062._ Independently compare measured results for live model P, actual BCH corrections, both installed commands and negative reads. Review examples, errors and ordinary behavior. Document the field, limits and interpretation. Commit 8.2.md and the handoff.
    - [ ] Milestone 8.3 — Phase review
        - [ ] T-064 — Review, test and report phase 8

            _Requires T-061, T-063._ After both delivery reviews close, reconcile the product documents and main checklist. Verify offline and live suites, lint, types, package artifacts, release readiness and source-only delivery. Record the phase review, campaign report, incorporated evidence and handoff.
