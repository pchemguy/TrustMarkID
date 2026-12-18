# Main documentation preparation

[DOCS_TASKS.md](DOCS_TASKS.md) owns the checklist. This record holds review decisions and evidence. [HANDOFF.md](HANDOFF.md) provides the last checkpoint.

## Current control

- The maintainer requested initial development with human document review. Use the default interactive, single pass (`interactive/onepass`) for the complete TrustMarkID scope. No document has advance approval.
- The maintainer authorized repository operations and required GitHub tracking throughout development. Publish each commit on `design-docs/main` and verify it before advancing. Integrate into `main` after acceptance and package review.
- The first review is the project brief. Hold architecture until the maintainer accepts the brief and the approval is published and reflected on GitHub. No implementation range has been selected.

## Scope and decisions

Use [Exploration Notes.md](../../Exploration%20Notes.md) throughout design, starting with blob `485bb07f9743dbbe885e542f6c707810e1c6d794` at the [starting commit](https://github.com/pchemguy/TrustMarkID/commit/f40226c9f4896cbe74852f905d774962ef3d8be8). The maintainer requires model P, binary encoding and decoding with error correction, and direct forwarding of embedding strength with a default of 1.5.

Track the notes through the documents that own each decision.

| Input | Where to check coverage |
| --- | --- |
| Project scope, commands, normalization and readback | Project brief, architecture and component responsibilities |
| Switches, detection outcomes, errors and saved copies | CLI and image processing contracts |
| Tags, integer widths, text encodings, end bits, padding and capacity | Data model, binary format and error correction contracts |
| Acceptance examples and upstream references | Specification, test coverage and implementation tasks |

Recheck the current notes against the completed documents, including all acceptance examples and upstream links. Resolve omissions or changes before deleting the file as requested. Update live links on removal and retain the source identity in this record.

Before implementing each eligible phase, verify the phase label, milestones, task issues and associations on GitHub. Publish a versioned GitHub release with notes after each verified, integrated phase. The package starts at `0.0.0` in [pyproject.toml](../../pyproject.toml). Reserve `0.1.0` for the first implementation release.

## Decisions and evidence

| Pass 1 | Status |
| --- | --- |
| DOCS-001 | Initialization checks are recorded below. |
| DOCS-002 | Project brief pending. |
| DOCS-003 through DOCS-009 | No decisions yet. |

## Initialization

The starting point is `main` at `f40226c9f4896cbe74852f905d774962ef3d8be8`.

- Verified all four root files byte for byte against that commit. Retained `AGENTS.md`, `AI_DISCLOSURE.md`, `SDD-MANAGER.md` and `SKILL_DISCOVERY_PROTOCOL.md`. No copies were needed and no partial setup decision is due.
- Reused the default manual logging scaffold already in `main` since `69ee57224b42180058739495ec18a60ec07c6cd9`. The [instructions](../ai-logs/AGENTS.md) and [template](../ai-logs/EXPLORE_DRIVE_TEMPLATE.md) match their bundled counterparts by blob ID. Established and verified `design-docs/ai-logs` at the starting commit for manual use. The scaffold needed no new commit or merge.
- Verified [sdd-docs-main](https://github.com/pchemguy/TrustMarkID/milestone/1) and all nine open issues against the [bundled definitions](../../.agents/plugins/sdd-manager/assets/DOCS_TRACKING_TEMPLATE.json) before creating branches or editing files. Each task had one issue with the expected markers, title, body and milestone. The checklist comes from the same bundled version, 0.16.5.

## Pending transitions

Verify publication of this initialization, then close [DOCS-001](https://github.com/pchemguy/TrustMarkID/issues/1) with evidence and confirm its state before proposing the brief.
