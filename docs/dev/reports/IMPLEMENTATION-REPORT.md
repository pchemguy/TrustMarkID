# TrustMarkID implementation report

**The v0.4.0 candidate is ready for publication.** All four commands passed the [acceptance cases](../SPEC.md#acceptance). An installed copy can preview an identifier without loading a model, mark a new image, check or read a stored mark, and attempt removal. Both writers reopen the saved file before reporting the result.

## Delivery and evidence

Implementation began from the approved documents at [3b5be2cd](https://github.com/pchemguy/TrustMarkID/commit/3b5be2cd2aa75c131cd1608d2077d67f4f7acae8). The [43 tasks](../TASKS.md) span 10 delivery milestones and four phase reviews. Each phase has a GitHub label, a milestone for each delivery or review and one issue per task. The final review includes this report. Its integration, tag and publication checks follow the review commit.

| Tasks | Delivery | Evidence | Release |
| --- | --- | --- | --- |
| T-001–T-018 | Plan, embed and read UInt36 and UInt64 PNGs | [Phase 1](phases/1/PHASE-REPORT.md) · [Preview](phases/1/1.1.md) · [Independent read](phases/1/1.2.md) · [Write](phases/1/1.3.md) | [v0.1.0](https://github.com/pchemguy/TrustMarkID/releases/tag/v0.1.0) at [10816d99](https://github.com/pchemguy/TrustMarkID/commit/10816d990e0cc2279596742014512d7cb0d1c452) |
| T-019–T-028 | Three ASCII encodings, preservation options and classification | [Phase 2](phases/2/PHASE-REPORT.md) · [Frames](phases/2/2.1.md) · [Selection](phases/2/2.2.md) · [Recovery](phases/2/2.3.md) | [v0.2.0](https://github.com/pchemguy/TrustMarkID/releases/tag/v0.2.0) at [cffdb0b2](https://github.com/pchemguy/TrustMarkID/commit/cffdb0b2e09262a7a700189ec915587c156ce58f) |
| T-029–T-035 | JPEG input, EXIF orientation and saved JPEG verification | [Phase 3](phases/3/PHASE-REPORT.md) · [Input](phases/3/3.1.md) · [Output](phases/3/3.2.md) | [v0.3.0](https://github.com/pchemguy/TrustMarkID/releases/tag/v0.3.0) at [249f12ee](https://github.com/pchemguy/TrustMarkID/commit/249f12ee975f81182c5bae11bf8355f67c5885fa) |
| T-036–T-043 | Optional model P remover and independent detection of saved copies | [Phase 4](phases/4/PHASE-REPORT.md) · [Adapter](phases/4/4.1.md) · [Command](phases/4/4.2.md) | [v0.4.0](https://github.com/pchemguy/TrustMarkID/releases/tag/v0.4.0) candidate from [fb9e3f9d](https://github.com/pchemguy/TrustMarkID/commit/fb9e3f9df4f8dc7775e24705f76d44f28b23b9da) |

## Reproducing the checks

On Linux, Python 3.12.16, Pillow 13.0.0, TrustMark 0.9.2, torch 2.7.1+cpu, torchvision 0.22.1+cpu and pytest 9.2.0 passed **236 tests**, including all 17 live tests. Ruff 0.17.8 and strict mypy 2.5.0 passed. The CLI ran from a wheel installed outside the checkout. The test suite compared captured streams and exit codes and exercised fresh installed processes.

Install the development dependencies from the repository root with `python -m pip install ".[dev]"`. Run `python -m pytest` for the offline tests. Set `TMID_LIVE=1` in the environment and rerun to include model downloads and inference. Run `ruff check tmid tools`, `ruff format --check tmid tools` and `mypy` at the root. See [contributor guidance](../../../AGENTS.md) and [release checks](../PLAN.md#review-and-release).

## What the tests establish

- [Independent frames](../spec/PAYLOAD.md#fixed-frames) and the [retained images](../../../tmid/tests/fixtures/README.md) guard against paired encoder and decoder mistakes. All five encodings and all four protected capacities were exercised with ECC in binary mode. The program selected the strongest fitting scheme, retained significant zeros and rejected identifiers exceeding 75 bits.
- The PNG and JPEG tests covered all four input and output combinations. The rotated JPEG became a correctly oriented 400 × 600 RGB PNG. Existing files survived collisions and failed operations retained the documented outputs.
- The model P remover used its own default strength. Independent checks agreed with the negative results on the saved charts and the [Adobe photograph](phases/4/4.2.md). Controlled tests established the status for surviving compatible and incompatible marks. A negative detection cannot guarantee erasure. Compatibility cannot authenticate an image or its author.

## Findings and dispositions

The [initial packaging review](phases/1/1.1.md) resolved test discovery and import behavior. The [final command review](phases/4/4.2.md) repaired the two links to the original PNG fixtures. All milestone and phase reviews report no outstanding corrective work. No release blocker remains.

## TODO

None. No deferred finding or unresolved finding ID was carried forward.

## Evidence limits and follow-up options

Windows, GPU execution and other Python or dependency versions were outside the tested environment. For a broader compatibility claim, rerun the installed tests on those targets. The synthetic charts and one high-resolution photograph show concrete recoveries. A representative corpus with repeated JPEG exports would help estimate field reliability. Neither check is required for the scoped release.

## Publication

Verify the two-parent merge and the release commit on `main`, rebuild and install that exact revision, compare version and notes, then verify the tag, published body, empty attachment list and latest-release status on [GitHub](https://github.com/pchemguy/TrustMarkID/releases). The source releases carry no uploaded wheels or model weights.
