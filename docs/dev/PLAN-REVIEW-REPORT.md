# TrustMarkID plan and layout review

## Current gate

**Ready.** Seven verification scopes cover the commands, payload types, supported images and measurements. All 23 milestones have outcomes and review owners.

## Checks and disposition

- The [plan](PLAN.md) specifies independent frame tests, controlled model results, saved copies and real model P reads. The [layout](layout.md) assigns selectors and integer width to the codec. The adapter supplies the detected scheme and the shared classifier handles invalid frames.
- Tests verify typed boundaries and type identity, including leading zeros, valid end bits and malformed padding. Scheme tests cover all selector pairs. The live tests construct a double mismatch independently using Adobe and check both the recovered bits and installed command output.
- Collection from the repository root and `tmid/` yields 389 tests. The build uses the root configuration. The release checks require a clean installation from the tagged source, an empty attachment inventory and verified notes.
- Each phase has a dedicated review with explicit milestone dependencies. No open finding.

## Reviewed inputs

| Document | Git blob |
| --- | --- |
| [SPEC.md](SPEC.md) | `90652c1b2df0bfb7d2a5caf4f39cb9487bc0af28` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `b9698e0b454ff2c3770d181787ff9efd3b150f61` |
| [SPEC-REVIEW-REPORT.md](SPEC-REVIEW-REPORT.md) | `ec4fb71f2eab98de4ea3e022d9dbd0f10ed8583f` |
| [PLAN.md](PLAN.md) | `6a6c8d33c53c13f956a675c329f2cfa53e7fcf5c` |
| [layout.md](layout.md) | `43a29daa9b0448c14876b1e2c655cbd2c58f99a6` |
| [../../pyproject.toml](../../pyproject.toml) | `4da4964d950ada58bcef2d1fbe90bc20390a5f30` |
