# Main documentation preparation

[DOCS_TASKS.md](DOCS_TASKS.md) owns the checklist. This record holds review decisions and evidence. [HANDOFF.md](HANDOFF.md) provides the last checkpoint.

## Current control

- The maintainer requested initial development with human document review. Use the default interactive, single pass (`interactive/onepass`) for the complete TrustMarkID scope. No document has advance approval.
- The maintainer authorized repository operations and required GitHub tracking throughout development. Preparation used `design-docs/main` with publication and readback of every commit. Its integration target is `main`.
- The maintainer accepted the brief, architecture, component design, specification with identifier format, delivery plan, layout and implementation tasks. The maintainer authorized final package review and integration into `main`. Pause at the preimplementation checkpoint. No implementation range has been selected.

## Scope and decisions

The maintainer's [original exploration notes](https://github.com/pchemguy/TrustMarkID/blob/f40226c9f4896cbe74852f905d774962ef3d8be8/Exploration%20Notes.md), blob `485bb07f9743dbbe885e542f6c707810e1c6d794`, informed the design through task preparation. The maintainer requires model P, binary encoding and decoding with error correction, and direct forwarding of embedding strength with a default of 1.5.

The following documents carry the decisions from the notes.

| Input | Design coverage |
| --- | --- |
| Project scope, commands, normalization and readback | Project brief, architecture and component responsibilities |
| Switches, detection outcomes, errors and saved copies | CLI and image processing contracts |
| Tags, integer widths, text encodings, end bits, padding and capacity | Data model, binary format and error correction contracts |
| Acceptance examples and upstream references | Specification, test coverage and implementation tasks |

Verified the unchanged source against the design and task list, including all 11 examples and three upstream references. The [coverage review](TASKS-REVIEW-REPORT.md#exploration-coverage) records the checks. The working file was removed with the task proposal as requested. Its original version remains accessible above.

Before implementing each eligible phase, verify the phase label, milestones, task issues and associations on GitHub. Publish a versioned GitHub release with notes after each verified, integrated phase. The package starts at `0.0.0` in [pyproject.toml](../../pyproject.toml). Reserve `0.1.0` for the first implementation release.

## Decisions and evidence

| Pass 1 | Status |
| --- | --- |
| DOCS-001 | Published [78271e4b](https://github.com/pchemguy/TrustMarkID/commit/78271e4b8e743d3c9c428cb612df8948c4c1aa00). Verified its branch, parent and tree, then confirmed [issue 1](https://github.com/pchemguy/TrustMarkID/issues/1) closed as completed with evidence. |
| DOCS-002 | The maintainer accepted [PROJECT.md](PROJECT.md) as presented in [e679c5b2](https://github.com/pchemguy/TrustMarkID/commit/e679c5b2c891bfd1922cc34b28fe668a91f4ddf6), blob `a621be9e9e4d8213c09c40a3dd5398e058677549`. Verified [approval commit 4ecf8086](https://github.com/pchemguy/TrustMarkID/commit/4ecf80860204852ec6b701468c1c86af24365c53) and [issue 2](https://github.com/pchemguy/TrustMarkID/issues/2) closed as completed with evidence. |
| DOCS-003 | The maintainer accepted [ARCHITECTURE.md](ARCHITECTURE.md) as presented in [2ead4038](https://github.com/pchemguy/TrustMarkID/commit/2ead403857ea10896521358076d89a6b52ea3ff4), blob `a4cee17d0bf6b997b8752eb02003f40cd309fbd4`. Verified [approval commit 88dfd270](https://github.com/pchemguy/TrustMarkID/commit/88dfd270eeb1bc1d4097c398656d528f562941b4) and [issue 3](https://github.com/pchemguy/TrustMarkID/issues/3) closed as completed with evidence. |
| DOCS-004 | The maintainer accepted [DECOMPOSITION.md](DECOMPOSITION.md) as presented in [458e993b](https://github.com/pchemguy/TrustMarkID/commit/458e993b9477a877ff81b1618cbf321be6f7cb9d), blob `512234fd28e364038605a6bbd270c6a596fb866c`, including its inline data model and API signatures. See the [component design review](#component-design-review). Verified [approval commit 9ec3ad66](https://github.com/pchemguy/TrustMarkID/commit/9ec3ad66f327bd3e63959d2a62ccec8378e8b0c1) and [issue 4](https://github.com/pchemguy/TrustMarkID/issues/4) closed as completed with evidence. |
| DOCS-005 | The maintainer accepted [SPEC.md](SPEC.md) at `0214435daa5d2a60816160e82abe1c84f893f302` and [spec/PAYLOAD.md](spec/PAYLOAD.md) at `99151d297c23412faea72fbe5972fdac40ed39b6` together as presented in [881024c9](https://github.com/pchemguy/TrustMarkID/commit/881024c9b6641a0e9696fc1389e37a0e49fe6b02). The [conformance report](SPEC-REVIEW-REPORT.md) at `360fe300bad70d1d58286c15bf8788ca86101e82` covers both contracts. Verified [approval commit 2ec59b3a](https://github.com/pchemguy/TrustMarkID/commit/2ec59b3a564c9f179ae6085e998c3ee7adcd74a8) and [issue 5](https://github.com/pchemguy/TrustMarkID/issues/5) closed as completed with evidence. |
| DOCS-006 | The maintainer accepted [PLAN.md](PLAN.md) as presented in [6093699a](https://github.com/pchemguy/TrustMarkID/commit/6093699a7fd7d4f1fcea81a3bdfe78769c8ce111), blob `ffa9947d16016e0ecd5afe6d431ef9e089f8c792`. The [strategy review](https://github.com/pchemguy/TrustMarkID/blob/6093699a7fd7d4f1fcea81a3bdfe78769c8ce111/docs/dev/PLAN-REVIEW-REPORT.md) at `99d2f71f8114bd3a7798a015a86f654cc2934f23` covers the four releases. Verified [approval commit 9c83ea2b](https://github.com/pchemguy/TrustMarkID/commit/9c83ea2b96e0ce137418f991d8ffccb498105be7) and [issue 6](https://github.com/pchemguy/TrustMarkID/issues/6) closed as completed with evidence. |
| DOCS-007 | The maintainer accepted [layout.md](layout.md) as presented in [cc0718dd](https://github.com/pchemguy/TrustMarkID/commit/cc0718ddc806f32bbcf0cd8c7cc0c274a0bb90fb), blob `e626331c5454354672a37ca3b9f3aeed6affee08`. The [combined review](PLAN-REVIEW-REPORT.md#revision-2) at `114ba9e30f63453302c9a2b61fa56679966a795c` covers the plan and layout. Verified the [acceptance commit](https://github.com/pchemguy/TrustMarkID/commit/53acdfb3d02fbcac4ab4993b328e9a77252269e8) and closure of [issue 7](https://github.com/pchemguy/TrustMarkID/issues/7). |
| DOCS-008 | The maintainer accepted [TASKS.md](TASKS.md) as presented in [10623ea0](https://github.com/pchemguy/TrustMarkID/commit/10623ea0ce16185d59338c0c632f7609c157302b), blob `9be4c1b7277a7505780fea96f796fc2ede8234bc`. The [task review](TASKS-REVIEW-REPORT.md) at `4291476d26dca1734979a233c77aa6280f99df37` covers all four phases, dependencies, review assignments and exploration examples. Verified the [approval commit](https://github.com/pchemguy/TrustMarkID/commit/c5d9596bc6d87dfe2251f7911562506cc01b9d51) and closure of [issue 8](https://github.com/pchemguy/TrustMarkID/issues/8). |
| DOCS-009 | The [package review](DOCS-QC-REPORT.md), blob `ed8e18019da48b5075425e2d910da2247a80119b`, passed against the [accepted package](https://github.com/pchemguy/TrustMarkID/commit/c5d9596bc6d87dfe2251f7911562506cc01b9d51). Verified initialization, approvals, the eight preceding issue closures, technical coverage and readiness for documentation integration. Verified the [published package](https://github.com/pchemguy/TrustMarkID/commit/1dfeaf5cd1ba468ea66811fa4f290aeb8b60d2bb) and closure of [issue 9](https://github.com/pchemguy/TrustMarkID/issues/9). |

### Brief review

Checked the four commands, identifier priorities and preservation switches, saved-image checks and detection limits against the exploration notes. Recalculated the text limits for all four protected capacities and the bit counts and scheme choices for all 11 examples, including the 76-bit rejection. Checked the cited [capacity table](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/CONFIG.md#L49-L60), [model P strength adjustment](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L465-L487) and [binary input handling](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L118-L125). These are document and source checks. Image operations have yet to be implemented or tested.

The acceptance includes both file handling decisions. A dry run requires neither model weights nor an output path. Embedding and removal refuse to overwrite an existing destination. The [payload contract](spec/PAYLOAD.md) now holds the format, padding rules and acceptance examples.

### Architecture review

Traced all four commands and the dry run against the accepted brief and exploration notes. Checked ownership of normalization, framing, scheme selection, model settings, image files and verification. The inspection path separates processing errors, no detection and both kinds of positive detection. The same distinction lets removal report a surviving watermark even when its identifier cannot be decoded.

Checked the linked Adobe sources for model initialization, scheme capacity, binary input handling and strength scaling. The proposal keeps model loading outside the codec and uses exclusive file creation to enforce the overwrite policy. An output can be visible before verification completes. This is a design review. No model inference or filesystem behavior has been tested.

### Component design review

Checked the five component boundaries against the accepted architecture and the command flows against the exploration notes. Parsed all 13 Python signatures using the Python 3.11 grammar. Checked the CLI options, shared result types, strength default, scheme order and the 40-bit and 76-bit examples. Verified the cited Adobe model loading and decoding behavior in source. These checks cover the design only.

The accepted design keeps Python interfaces internal and makes the dry run a capacity check that skips image I/O.

### Specification review

The [specification](SPEC.md) covers the four commands, dry run, model calls and saved-image outcomes. The [format contract](spec/PAYLOAD.md) carries the tags, end bits, padding rules, capacities and all 11 examples from the exploration notes. The [conformance report](SPEC-REVIEW-REPORT.md) records checks and corrections for both documents.

The accepted specification retains the image argument for dry runs, reports the plan as JSON and assigns distinct statuses to unsuccessful outcomes, invalid input and processing errors. It accepts finite positive strength values. It limits image handling to opaque single-frame PNG and JPEG, applies EXIF orientation and omits source metadata. It keeps created files on failure and warns about incomplete writes.

### Delivery plan review

The accepted [plan](PLAN.md) defines four cumulative source releases. Numeric IDs on PNG provide the first verified round trip. Text and `check` follow, then JPEG, then removal. The [strategy review](PLAN-REVIEW-REPORT.md#revision-1) traces the contracts, exploration examples, ten delivery milestones and four phase reviews. It records the order of text decoding and writing, and separates review from integration and release.

Each release uses a version tag and GitHub notes without separate uploads. No phase has been activated.

### Repository layout review

The accepted [layout](layout.md) retains the declared package and test roots, maps each component to a module and focused tests, and separates installed-command checks from live model checks. It places independent payload examples and compatibility images under `tmid/tests/fixtures/`.

The [combined assessment](PLAN-REVIEW-REPORT.md#revision-2) identifies configuration work for implementation. Use `pyproject.toml` for runtime dependencies, testing, type checking and lint paths. Reconcile the two pytest configurations and verify collection and logging before retiring the nested file. No package, tool or test configuration has changed.

### Task list review

The [task list](TASKS.md) preserves the four phases and 14 milestones of the [plan](PLAN.md). It assigns 35 delivery tasks and eight dedicated reviews. Six delivery tasks also own their milestone review. The [recheck](TASKS-REVIEW-REPORT.md#revision-1) confirmed that the task hierarchy, prerequisites and evidence assignments agree with the plan and layout. All implementation tasks remain unchecked. No implementation phase has been activated.

## Initialization

The starting point is `main` at `f40226c9f4896cbe74852f905d774962ef3d8be8`.

- Verified all four root files byte for byte against that commit. Retained `AGENTS.md`, `AI_DISCLOSURE.md`, `SDD-MANAGER.md` and `SKILL_DISCOVERY_PROTOCOL.md`. No copies were needed and no partial setup decision is due.
- Reused the default manual logging scaffold already in `main` since `69ee57224b42180058739495ec18a60ec07c6cd9`. The [instructions](../ai-logs/AGENTS.md) and [template](../ai-logs/EXPLORE_DRIVE_TEMPLATE.md) match their bundled counterparts by blob ID. Established and verified `design-docs/ai-logs` at the starting commit for manual use. The scaffold needed no new commit or merge.
- Verified [sdd-docs-main](https://github.com/pchemguy/TrustMarkID/milestone/1) and all nine open issues against the [bundled definitions](../../.agents/plugins/sdd-manager/assets/DOCS_TRACKING_TEMPLATE.json) before creating branches or editing files. Each task had one issue with the expected markers, title, body and milestone. The checklist comes from the same bundled version, 0.16.5.

## Integration and next decision

The integration combines `main` at [f40226c9](https://github.com/pchemguy/TrustMarkID/commit/f40226c9f4896cbe74852f905d774962ef3d8be8) and `design-docs/main` at [1dfeaf5c](https://github.com/pchemguy/TrustMarkID/commit/1dfeaf5cd1ba468ea66811fa4f290aeb8b60d2bb). All nine documentation issues closed before integration. [HANDOFF.md](HANDOFF.md) identifies the merge by its ordered parents. Verify publication on `main` before closing the [documentation milestone](https://github.com/pchemguy/TrustMarkID/milestone/1). The next decision is the maintainer's implementation range.
