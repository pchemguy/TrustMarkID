# Main documentation preparation

[DOCS_TASKS.md](DOCS_TASKS.md) owns the checklist. This record holds review decisions and evidence. [HANDOFF.md](HANDOFF.md) provides the last checkpoint.

## Current control

- The maintainer requested initial development with human document review. Use the default interactive, single pass (`interactive/onepass`) for the complete TrustMarkID scope. No document has advance approval.
- The maintainer authorized repository operations and required GitHub tracking throughout development. Publish each commit on `design-docs/main` and verify it before advancing. Integrate into `main` after acceptance and package review.
- The maintainer accepted the project brief, architecture and component design and requested the specification. The next review covers the specification, its contracts and the conformance report. Hold planning until that review is complete. No implementation range has been selected.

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
| DOCS-001 | Published [78271e4b](https://github.com/pchemguy/TrustMarkID/commit/78271e4b8e743d3c9c428cb612df8948c4c1aa00). Verified its branch, parent and tree, then confirmed [issue 1](https://github.com/pchemguy/TrustMarkID/issues/1) closed as completed with evidence. |
| DOCS-002 | The maintainer accepted [PROJECT.md](PROJECT.md) as presented in [e679c5b2](https://github.com/pchemguy/TrustMarkID/commit/e679c5b2c891bfd1922cc34b28fe668a91f4ddf6), blob `a621be9e9e4d8213c09c40a3dd5398e058677549`. Verified [approval commit 4ecf8086](https://github.com/pchemguy/TrustMarkID/commit/4ecf80860204852ec6b701468c1c86af24365c53) and [issue 2](https://github.com/pchemguy/TrustMarkID/issues/2) closed as completed with evidence. |
| DOCS-003 | The maintainer accepted [ARCHITECTURE.md](ARCHITECTURE.md) as presented in [2ead4038](https://github.com/pchemguy/TrustMarkID/commit/2ead403857ea10896521358076d89a6b52ea3ff4), blob `a4cee17d0bf6b997b8752eb02003f40cd309fbd4`. Verified [approval commit 88dfd270](https://github.com/pchemguy/TrustMarkID/commit/88dfd270eeb1bc1d4097c398656d528f562941b4) and [issue 3](https://github.com/pchemguy/TrustMarkID/issues/3) closed as completed with evidence. |
| DOCS-004 | The maintainer accepted [DECOMPOSITION.md](DECOMPOSITION.md) as presented in [458e993b](https://github.com/pchemguy/TrustMarkID/commit/458e993b9477a877ff81b1618cbf321be6f7cb9d), blob `512234fd28e364038605a6bbd270c6a596fb866c`, including its inline data model and API signatures. See the [component design review](#component-design-review). |
| DOCS-005 through DOCS-009 | No decisions yet. |

### Brief review

Checked the four commands, identifier priorities and preservation switches, saved-image checks and detection limits against the exploration notes. Recalculated the text limits for all four protected capacities and the bit counts and scheme choices for all 11 examples, including the 76-bit rejection. Checked the cited [capacity table](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/CONFIG.md#L49-L60), [model P strength adjustment](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L465-L487) and [binary input handling](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L118-L125). These are document and source checks. Image operations have yet to be implemented or tested.

The acceptance includes both file handling decisions. A dry run requires neither model weights nor an output path. Embedding and removal refuse to overwrite an existing destination. The detailed format, padding rules and acceptance examples remain in the notes for subsequent design work.

### Architecture review

Traced all four commands and the dry run against the accepted brief and exploration notes. Checked ownership of normalization, framing, scheme selection, model settings, image files and verification. The inspection path separates processing errors, no detection and both kinds of positive detection. The same distinction lets removal report a surviving watermark even when its identifier cannot be decoded.

Checked the linked Adobe sources for model initialization, scheme capacity, binary input handling and strength scaling. The proposal keeps model loading outside the codec and uses exclusive file creation to enforce the overwrite policy. An output can be visible before verification completes. This is a design review. No model inference or filesystem behavior has been tested.

### Component design review

Checked the five component boundaries against the accepted architecture and the command flows against the exploration notes. Parsed all 13 Python signatures using the Python 3.11 grammar. Checked the CLI options, shared result types, strength default, scheme order and the 40-bit and 76-bit examples. Verified the cited Adobe model loading and decoding behavior in source. These checks cover the design only.

The accepted design keeps Python interfaces internal and makes the dry run a capacity check that skips image I/O. The specification still needs the precise binary format and acceptance cases from the notes, CLI syntax and output, supported image formats and the disposition of files after a failed write or verification.

## Initialization

The starting point is `main` at `f40226c9f4896cbe74852f905d774962ef3d8be8`.

- Verified all four root files byte for byte against that commit. Retained `AGENTS.md`, `AI_DISCLOSURE.md`, `SDD-MANAGER.md` and `SKILL_DISCOVERY_PROTOCOL.md`. No copies were needed and no partial setup decision is due.
- Reused the default manual logging scaffold already in `main` since `69ee57224b42180058739495ec18a60ec07c6cd9`. The [instructions](../ai-logs/AGENTS.md) and [template](../ai-logs/EXPLORE_DRIVE_TEMPLATE.md) match their bundled counterparts by blob ID. Established and verified `design-docs/ai-logs` at the starting commit for manual use. The scaffold needed no new commit or merge.
- Verified [sdd-docs-main](https://github.com/pchemguy/TrustMarkID/milestone/1) and all nine open issues against the [bundled definitions](../../.agents/plugins/sdd-manager/assets/DOCS_TRACKING_TEMPLATE.json) before creating branches or editing files. Each task had one issue with the expected markers, title, body and milestone. The checklist comes from the same bundled version, 0.16.5.

## Pending transitions

Before specification work, verify publication of the accepted component design and its checked task, then close and verify [issue 4](https://github.com/pchemguy/TrustMarkID/issues/4).
