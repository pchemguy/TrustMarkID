# TrustMarkID implementation task review

## Current gate

**Ready.** All 49 product tasks have one active owner. Phase 5 covers inspection statistics. See [Revision 2](#revision-2) for the reviewed inputs and disposition.

## Original gate at project preparation

**Ready for human review.** [TASKS.md](TASKS.md) at `9be4c1b7277a7505780fea96f796fc2ede8234bc` covers the four approved phases. Both findings are resolved in [Revision 1](#revision-1). No task is complete. The [decision record](DOCS_PREPARATION.md#task-list-review) tracks acceptance. No product code or model ran during this review.

The [accepted layout commit](https://github.com/pchemguy/TrustMarkID/commit/53acdfb3d02fbcac4ab4993b328e9a77252269e8) contains the governing documents and reviews below. The specification review covers the format contract. The combined plan review covers the layout. Their recorded source identities match the accepted documents.

| Source | Git blob |
| --- | --- |
| [PROJECT.md](PROJECT.md) | `a621be9e9e4d8213c09c40a3dd5398e058677549` |
| [ARCHITECTURE.md](ARCHITECTURE.md) | `a4cee17d0bf6b997b8752eb02003f40cd309fbd4` |
| [DECOMPOSITION.md](DECOMPOSITION.md) | `512234fd28e364038605a6bbd270c6a596fb866c` |
| [SPEC.md](SPEC.md) | `0214435daa5d2a60816160e82abe1c84f893f302` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `99151d297c23412faea72fbe5972fdac40ed39b6` |
| [SPEC-REVIEW-REPORT.md](SPEC-REVIEW-REPORT.md) | `360fe300bad70d1d58286c15bf8788ca86101e82` |
| [PLAN.md](PLAN.md) | `ffa9947d16016e0ecd5afe6d431ef9e089f8c792` |
| [layout.md](layout.md) | `e626331c5454354672a37ca3b9f3aeed6affee08` |
| [PLAN-REVIEW-REPORT.md](PLAN-REVIEW-REPORT.md) | `114ba9e30f63453302c9a2b61fa56679966a795c` |
| [Exploration Notes.md](https://github.com/pchemguy/TrustMarkID/blob/f40226c9f4896cbe74852f905d774962ef3d8be8/Exploration%20Notes.md) | `485bb07f9743dbbe885e542f6c707810e1c6d794` |

## Initial review

Codex reviewed the first draft, `779b2f815560d290ba04785449463595e80be82d`, on 2026-12-18. The review followed each [milestone exit](PLAN.md) through the [component interfaces](DECOMPOSITION.md), [test locations](layout.md#integration-tests-and-fixtures) and [system cases](SPEC.md#acceptance). The table counts work that contributes to delivery. The last column identifies who reviews the whole milestone and commits its report and handoff.

| Milestone | Delivery tasks | Count | Reason for the boundary | Review owner |
| --- | --- | ---: | --- | --- |
| [1.1](TASKS.md#phase-1--numeric-identifiers-on-png) | T-001–004 | 4 | Package and collect tests before exercising integer selection and an installed preview with neither images nor weights. | T-005 |
| 1.2 | T-006–010 | 5 | Decode a known frame, load a PNG and connect model P to inspection and `read`. A sample marked directly with Adobe can expose a shared wrapper error. | T-011 |
| 1.3 | T-012–016 | 5 | Separate model input, exclusive creation and verification of reopened bytes. Exercise both widths through the CLI and installed candidate. | T-017 |
| [2.1](TASKS.md#phase-2--text-identifiers-and-inspection) | T-019–021 | 3 | Separate end-bit decoding from ASCII6 padding. Reuse inspection for classification and escaped output before text writing. | Included in T-021 |
| 2.2 | T-022–024 | 3 | Isolate normalization, framing and the CLI preview so an incorrect scheme can be diagnosed without inference. | Included in T-024 |
| 2.3 | T-025–027 | 3 | Reuse the PNG writer. Compare planned and recovered type and value, exercise all four schemes live and recheck older copies. | Included in T-027 |
| [3.1](TASKS.md#phase-3--jpeg-input-and-output) | T-029–031 | 3 | Load by content and inspect JPEGs before checking orientation and metadata in a lossless destination. | Included in T-031 |
| 3.2 | T-032–034 | 3 | Verify a compressed file with controlled readback changes and a real recovery. Separate a mismatch from a processing failure. | Included in T-034 |
| [4.1](TASKS.md#phase-4--watermark-removal) | T-036–037 | 2 | The optional remover has two independent risks, weight loading and actual inference. A live check isolates these before file handling. Another split would repeat adapter setup. | Included in T-037 |
| 4.2 | T-038–041 | 4 | Reuse file handling for removal, expose both outcomes, inspect saved copies independently and check the complete installation. | T-042 |

The ten delivery milestones contain 35 delivery tasks, six of which include the review. The four larger milestones each have a separate review task. Phase reviews 1.4, 2.4, 3.3 and 4.3 each have one additional task, T-018, T-028, T-035 and T-043 respectively. The total is 43. T-043 also consolidates findings from the complete implementation.

| Finding | Location and consequence | Disposition |
| --- | --- | --- |
| T1 | The draft joined titles and instructions in the same rendered checkbox label. T-001 read as a single run-on instruction, and dependency text appeared inside later labels. | Resolved in Revision 1 |
| T2 | T-014 required the original model instance but did not explicitly test a different scheme returned by the decoder. Reusing the encoder's scheme could pass a normal round trip. | Resolved in Revision 1 |

## Revision 1

The revised list has the current identity above. The upstream documents and all task IDs, parents and counts are unchanged.

- **T1**. Each description now occupies its own paragraph under the task. Rendering as GitHub Flavored Markdown produced 61 unchecked items and 43 separate task descriptions. The tracking parser read 18, 10, 7 and 8 tasks for the four phases.
- **T2**. T-008 maps each returned version and preserves an unknown version as `None`. T-014 now requires using the decoder's scheme even when it differs from the encoding scheme. T-009 and T-021 cover classification. T-025 rejects a recovered ASCII6 `7` for a requested UInt36 `7`.
- Matched phase and milestone names to the plan and checked unique IDs, prerequisites, closure order and report paths. Every dependency points backward. Each delivery review depends on the rest of its milestone. Each phase review depends on its delivery reviews and waits for closure. The final review depends transitively on the preceding 42 tasks.
- Checked the [release sequence](PLAN.md#review-and-release). T-016, T-027, T-034 and T-041 prepare and test candidates. Each phase requires integration, retesting the exact commit on `main`, tagging and verifying the published release before the next phase. T-002 preserves the historical configuration link when retiring the nested pytest file.

## Exploration coverage

The original notes had the same blob on `main` and the design branch at review. The following checks account for their content before removing the working file.

| Original decision | Contract and executable checks |
| --- | --- |
| Model P, binary operation, protection and strength | [Model boundary](SPEC.md#model-boundary) and [capacity table](spec/PAYLOAD.md#framing) retain all three pinned Adobe references. T-008 and T-012 check decoder and encoder options, capacity before encoding and unscaled strength. T-036 isolates the remover. |
| Four commands, dry run and interpretation | [Command results](SPEC.md#command-results) map to T-004, T-010, T-015, T-021, T-024 and T-039. T-041 checks that documentation limits claims about authenticity and erasure. |
| Normalization and payload boundaries | Compared all five tags and four scheme rows. Recalculated all 12 text limits and the next lengths. T-003, T-006 and T-019–024 cover integer widths, quotes, preservation switches, separator rollback, end bits and malformed padding. The [fixed frames](spec/PAYLOAD.md#fixed-frames) distinguish a final ASCII6 `001000` from padding. |
| Reference examples | Matched all 11 [cases](spec/PAYLOAD.md#acceptance-examples) and recalculated bit counts and the first fitting scheme for each. T-024 checks every preview or rejection, including 76 bits against 75. T-025–027 compare saved IDs with previews. |
| Source protection and saved-copy outcomes | T-007 and T-013–017 cover read-only input, collisions, partial files and typed verification. T-029–035 extend these checks to JPEG. T-038–042 cover surviving detections and errors on removal. |

No design or task-list blocker remains. Actual model compatibility, recovery and visual quality require the planned implementation checks.

## Revision 2

Transferred T-044–T-049 from the completed feature checklist with unchanged IDs, dependency order, status and evidence links. The two delivery milestones have two and three tasks respectively. Both include review in their last task. A dedicated one-task phase review follows them. The measurement task precedes the observer so numerical behavior has independent coverage. Earlier acceptance remains satisfied by the unchanged ordinary interface. Archived lists are historical only.

Reviewed [TASKS](TASKS.md) `d8b92e231fd39a61a641d02208147efdba26d644`, [PLAN](PLAN.md) `ae239f4a9cc93abab387f4095d25b57da5429091`, [layout](layout.md) `333c280fe7986ec64b446c92f6f19858212a6dc0`, [SPEC](SPEC.md) `1be5570adfe53e2c244f52273380b7807003de3e`, [DECOMPOSITION](DECOMPOSITION.md) `7967e716e75aee2498f39f44fd74ed209448c1a3`. Earlier resolved findings remain closed. No new blocker. The [accepted change](https://github.com/pchemguy/TrustMarkID/tree/cbf27ec132c832ebbbded0552f8cb126a8b378a9/docs/dev) supplies the feature contract and acceptance criteria.
