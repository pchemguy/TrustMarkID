# Documentation controls

The [documentation checklist](DOCS_TASKS.md) owns preparation. The [implementation checklist](TASKS.md) owns product tasks. The [handoff](HANDOFF.md) identifies the active scope. The [documentation review](DOCS-QC-REPORT.md) maps the design to the checks.

## Current control

Require maintainer acceptance or explicit delegation for each document decision. Verify the GitHub phase label, milestones, task issues and associations before implementation. Publish a tagged GitHub release with notes for each verified, integrated phase.

## Scope and decisions

| Topic | Governing documents |
| --- | --- |
| Purpose, constraints and user outcomes | [Project brief](PROJECT.md) |
| Responsibilities and internal interfaces | [Architecture](ARCHITECTURE.md) and [component design](DECOMPOSITION.md) |
| Invocation, results, measurements, errors and files | [Command contract](SPEC.md) |
| Type codes, protected scheme selectors, normalization and framing | [Identifier format](spec/PAYLOAD.md) |
| Verification and ownership | [Delivery plan](PLAN.md), [layout](layout.md) and [tasks](TASKS.md) |

## Decisions and evidence

The [documentation milestone](https://github.com/pchemguy/TrustMarkID/milestone/1) identifies the nine preparation tasks. Each commit identifies the exact inputs to its decision. The [decision record](https://github.com/pchemguy/TrustMarkID/blob/4b1d977c278a18332dda6c3e0a677a6d72f4b25c/docs/dev/DOCS_PREPARATION.md#decisions-and-evidence) contains the acceptance evidence, including publication checks and reviewed file identities.

| Task | Scope | Decision commit |
| --- | --- | --- |
| [DOCS-001](https://github.com/pchemguy/TrustMarkID/issues/1) | Repository setup | [78271e4b](https://github.com/pchemguy/TrustMarkID/commit/78271e4b8e743d3c9c428cb612df8948c4c1aa00) |
| [DOCS-002](https://github.com/pchemguy/TrustMarkID/issues/2) | Project brief | [4ecf8086](https://github.com/pchemguy/TrustMarkID/commit/4ecf80860204852ec6b701468c1c86af24365c53) |
| [DOCS-003](https://github.com/pchemguy/TrustMarkID/issues/3) | Architecture | [88dfd270](https://github.com/pchemguy/TrustMarkID/commit/88dfd270eeb1bc1d4097c398656d528f562941b4) |
| [DOCS-004](https://github.com/pchemguy/TrustMarkID/issues/4) | Component design | [9ec3ad66](https://github.com/pchemguy/TrustMarkID/commit/9ec3ad66f327bd3e63959d2a62ccec8378e8b0c1) |
| [DOCS-005](https://github.com/pchemguy/TrustMarkID/issues/5) | Command and payload specifications | [2ec59b3a](https://github.com/pchemguy/TrustMarkID/commit/2ec59b3a564c9f179ae6085e998c3ee7adcd74a8) |
| [DOCS-006](https://github.com/pchemguy/TrustMarkID/issues/6) | Delivery plan | [9c83ea2b](https://github.com/pchemguy/TrustMarkID/commit/9c83ea2b96e0ce137418f991d8ffccb498105be7) |
| [DOCS-007](https://github.com/pchemguy/TrustMarkID/issues/7) | Repository layout | [53acdfb3](https://github.com/pchemguy/TrustMarkID/commit/53acdfb3d02fbcac4ab4993b328e9a77252269e8) |
| [DOCS-008](https://github.com/pchemguy/TrustMarkID/issues/8) | Implementation tasks | [c5d9596b](https://github.com/pchemguy/TrustMarkID/commit/c5d9596bc6d87dfe2251f7911562506cc01b9d51) |
| [DOCS-009](https://github.com/pchemguy/TrustMarkID/issues/9) | Package review | [1dfeaf5c](https://github.com/pchemguy/TrustMarkID/commit/1dfeaf5cd1ba468ea66811fa4f290aeb8b60d2bb) |

The [BCH validation campaign](features/004_99bf92a-bch-validation/README.md) covers the Adobe revision, experiment provenance and measured distance. [Its decision record](features/004_99bf92a-bch-validation/FEATURE_PREPARATION.md) identifies the accepted scope and verification inputs.

The [feature records](features/) identify the owners and checks for each campaign. The governing documents above define the supported behavior.
