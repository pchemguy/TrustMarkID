# TrustMarkID plan and layout review

## Current gate

**Ready.** Eight phases cover the commands, payload types, supported images and measurements. All 26 milestones have outcomes and review owners.

## Checks and disposition

- Phase 8 verifies the direct Git requirement, experiment metadata and upstream negative and positive controls before testing distance on installed commands. The adapter owns the reference encoding. The experiment utility stays outside the wheel.
- The [plan](PLAN.md) specifies independent frame tests, controlled model results, saved copies and real model P reads. The [layout](layout.md) assigns selectors and integer width to the codec. The adapter supplies the detected scheme and the shared classifier handles invalid frames.
- Tests verify typed boundaries and type identity, including leading zeros, valid end bits and malformed padding. Scheme tests cover all selector pairs. The live tests construct a double mismatch independently using Adobe and check both the recovered bits and installed command output.
- Collection from the repository root and `tmid/` yields 424 tests. The build uses the root configuration. The release checks require a clean installation from the tagged source, an empty attachment inventory and verified notes.
- Each phase has a dedicated review with explicit milestone dependencies. No open finding.

## Reviewed inputs

| Document | Git blob |
| --- | --- |
| [SPEC.md](SPEC.md) | `cf4f7408bcd04ed0dd7476b626e4e715690a3a08` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `b9698e0b454ff2c3770d181787ff9efd3b150f61` |
| [SPEC-REVIEW-REPORT.md](SPEC-REVIEW-REPORT.md) | `4613a7ba3210620309dc8fd20be5182c140cdc73` |
| [PLAN.md](PLAN.md) | `622644ec3eceff8667ce1b4480e325dab656072b` |
| [layout.md](layout.md) | `fcc652e4b5c91d75d21dc8c859b61fda7a9ae8c4` |
| [../../pyproject.toml](../../pyproject.toml) | `1417c88e9ac7729634b43a4554e080b630bb2113` |
