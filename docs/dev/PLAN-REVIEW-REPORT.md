# TrustMarkID delivery plan review

## Current gate

**Ready for review of the delivery strategy.** [PLAN.md](PLAN.md) at Git blob `ffa9947d16016e0ecd5afe6d431ef9e089f8c792` is the complete strategy. Both findings below are resolved. The [decision record](DOCS_PREPARATION.md#decisions-and-evidence) tracks human acceptance. Physical placement remains unassessed. Task generation requires the accepted strategy, layout and combined review.

The following inputs were checked at [2ec59b3a](https://github.com/pchemguy/TrustMarkID/commit/2ec59b3a564c9f179ae6085e998c3ee7adcd74a8). The specification review covers the same contract and design blobs. Its two findings were resolved before acceptance.

| Input | Git blob |
| --- | --- |
| [PROJECT.md](PROJECT.md) | `a621be9e9e4d8213c09c40a3dd5398e058677549` |
| [ARCHITECTURE.md](ARCHITECTURE.md) | `a4cee17d0bf6b997b8752eb02003f40cd309fbd4` |
| [DECOMPOSITION.md](DECOMPOSITION.md), including internal APIs and types | `512234fd28e364038605a6bbd270c6a596fb866c` |
| [SPEC.md](SPEC.md) | `0214435daa5d2a60816160e82abe1c84f893f302` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `99151d297c23412faea72fbe5972fdac40ed39b6` |
| [SPEC-REVIEW-REPORT.md](SPEC-REVIEW-REPORT.md) | `360fe300bad70d1d58286c15bf8788ca86101e82` |
| [Exploration Notes.md](https://github.com/pchemguy/TrustMarkID/blob/2ec59b3a564c9f179ae6085e998c3ee7adcd74a8/Exploration%20Notes.md) | `485bb07f9743dbbe885e542f6c707810e1c6d794` |
| [pyproject.toml](../../pyproject.toml) | `bc517768084186e3761acdb5a3c74aeff052ae2d` |
| [tmid/pytest.ini](../../tmid/pytest.ini) | `5eead4d0d4c062cc5f903889edd27d1bd5765947` |

## Initial review

Codex reviewed the strategy on 2026-12-18, starting with content identity `c9f62c0669d28989c2376277ac68cab4f43f8cb0`. The assessment traced the [user outcomes](PROJECT.md#working-with-an-image) through the [five components](ARCHITECTURE.md#responsibilities-and-dependencies) to the [acceptance cases](SPEC.md#acceptance). Each phase preserves the preceding working release.

| Phase | Delivery milestones | Excluded review | Scope and dependency assessment |
| --- | ---: | --- | --- |
| [1 · Numeric PNG](PLAN.md#phase-1--numeric-identifiers-on-png) | 3 | 1.4 | An installed CLI marks a copy and recovers an ID independently. Both integer widths test scheme selection. A preview alone would leave actual recovery unproven. PNG keeps compression and text framing out of the first diagnosis. |
| [2 · Text and inspection](PLAN.md#phase-2--text-identifiers-and-inspection) | 3 | 2.4 | The full decoder supports classification across all assigned tags. Preview and verified writing share the same text decision. Prior integer copies check compatibility. |
| [3 · JPEG](PLAN.md#phase-3--jpeg-input-and-output) | 2 | 3.3 | The two milestones have independent value. Oriented JPEG input can produce a lossless PNG. JPEG output needs that loader for readback and tests the separate risk of compression. Additional splits would repeat the same file checks. |
| [4 · Removal](PLAN.md#phase-4--watermark-removal) | 2 | 4.3 | The first milestone isolates the optional model and weight failures. The second applies the existing file and inspection contracts to a new user operation. This narrow split distinguishes failed inference from a surviving mark without duplicating the image pipeline. |

| Finding | Location and consequence | Disposition |
| --- | --- | --- |
| P1 | Phase 2 extended the shared plan before text inspection. An intermediate writer could accept an ID the reader could not verify. | Resolved in Revision 1 |
| P2 | The final review rows referred to completing release checks. A published tag cannot be verified until after integration, which itself requires completed review. | Resolved in Revision 1 |

## Revision 1

The corrected [plan](PLAN.md) has the current blob above. Governing inputs are unchanged. Text inspection now precedes text planning and writing. The [review and release sequence](PLAN.md#review-and-release) separates review closure, integration, verification of the merged source, tagging and publication.

| Contract | Confirmed delivery and verification route |
| --- | --- |
| [CLI and results](SPEC.md#command-results) | 1.1–1.3 cover dry run, reading, embedding, streams and failures. 2.1 adds three-way classification and escaped text. 4.2 covers both removal results. Each phase rechecks the commands it ships. |
| [Identifier format](spec/PAYLOAD.md) | 1.1–1.3 exercise the integer boundaries and independent frames. 2.1–2.3 cover text validation, switches, padding, all 11 cases, capacity limits and typed mismatches. `007` is never coerced. |
| [Model](SPEC.md#model-boundary) and [inspection](SPEC.md#inspection) | 1.2–1.3 establish live recovery, binary mode, error correction, capacity and strength. 2.1–2.3 extend classification and scheme coverage. 4.1–4.2 check conditional loading and the saved result, including a surviving incompatible mark. |
| [Image files](SPEC.md#image-files) | 1.2–1.4 cover source handling, exclusive writes, closure, reopening and failures. 3.1–3.3 add orientation, compression and the four format combinations. 4.2 reuses those guarantees. |
| [Review and release](PLAN.md#review-and-release) | Each phase has one final review task after its delivery milestones. The plan includes regression evidence, blocker repair, reports, handoff, final aggregation, installed-package checks and GitHub publication from the verified source. |

Checked ten delivery and four review milestones for unique ordered identities, dependencies and coverage of the nine system acceptance cases. Rechecked the identifier examples and limits. Parsed the five plan tables as GitHub-flavored Markdown and checked links and anchors, including all six main specification sections. No strategy blocker remains.

The repository declares Python 3.11+ and a console entry point. The inspected Linux environment had Python 3.12 and Pillow but lacked TrustMark, PyTorch, pytest and the declared build backend. No installation, inference or release was attempted. Model and dependency compatibility require live evidence in phase 1. The layout review must connect packaging, imports, tests and documentation to their physical owners before tasks can be derived.
