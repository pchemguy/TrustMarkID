# TrustMarkID delivery plan

The [specification](SPEC.md) and [identifier format](spec/PAYLOAD.md) define the behavior of the installed CLI. The [implementation tasks](TASKS.md) group the checks below by phase and milestone. Each phase has a dedicated review.

## Phase 1 — Numeric identifiers on PNG

Verify both integer widths on opaque single-frame PNGs. Preserve the input as a string through CLI parsing so `007` selects text.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **1.1 · Preview an integer** | Install the Python 3.11+ package and run `tmid embed --dry-run missing.png 68719476736` through the [console entry point](DECOMPOSITION.md#command-line-and-application-operations). Verify the JSON plan for UInt64, 68 bits and `BCH_4`. Check [integer selection](spec/PAYLOAD.md#choosing-the-stored-identifier), quoting, both width boundaries, zero and overflow. Exercise help, invalid arguments and strength validation. Confirm that planning touches neither path and never imports TrustMark. |
| **1.2 · Read a known mark** | Integrate [PNG loading](SPEC.md#image-files), model P, binary decoding, [frame validation](spec/PAYLOAD.md#reading-a-frame) and shared inspection through `read`. Prepare a test image outside `tmid` by giving Adobe an independent [integer frame](spec/PAYLOAD.md#fixed-frames). Recover its exact ID through the installed CLI. Distinguish a negative flag, an incompatible payload and a processing error. Include transparent, multi-frame and unreadable images, missing weights and malformed model responses. |
| **1.3 · Mark a copy** | Reuse the preview's [encoding plan](DECOMPOSITION.md#identifier-codec) for `embed`. Reject a capacity mismatch before encoding. Confirm that `tmid` passes `1.5` or the user's override unchanged as `WM_STRENGTH`. Save exclusively, close, reopen and compare kind and value. Demonstrate a live round trip for each width and read the saved copies in a fresh process. Distinguish wrong type or value, no detection and incompatible frames from a failure to inspect the file. |
| **1.4 · Phase review** | Check the installed preview, embed and read sequence on independent PNGs. Verify source bytes, typed recovery, collision safety, diagnostics and documented limits. |

## Phase 2 — Text identifiers and inspection

Use independently constructed frames to distinguish encoding errors from classification or presentation errors.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **2.1 · Read and classify** | Validate independently supplied ASCII5, ASCII6 and ASCII7 [frames](spec/PAYLOAD.md#fixed-frames). Cover end bits, zero groups, partial padding, invalid type and width combinations and nonminimal valid frames. Connect `check` and `read` to [one inspection](SPEC.md#inspection). Exercise all three classifications, escaped controls and leading zeros without renormalization. |
| **2.2 · Preview a text ID** | Check `plan` and the dry run against [text selection](spec/PAYLOAD.md#choosing-the-stored-identifier), the three preservation switches and [framing](spec/PAYLOAD.md#framing). Match all 11 [reference cases](spec/PAYLOAD.md#acceptance-examples), including separator rollback and the 76-bit rejection. Check all 12 character limits and the next lengths. For each valid input verify the strongest scheme that fits. |
| **2.3 · Embed the previewed text** | Exercise each text kind through the PNG writer. Cover all four schemes across live numeric and text reads. Compare `acme-co` at defaults (`ACME_CO`, 40 bits) with `--keep-dashes --strength 0.8` (`ACME-CO`, 46 bits in a 61-bit frame). Verify that ASCII6 `7` fails verification against UInt36 `7`. Reject oversize input before image access. |
| **2.4 · Phase review** | Read freshly marked copies for both integer widths and demonstrate `embed`, `check` and `read` on marked PNGs. Verify the [command results](SPEC.md#command-results) for every supported command. |

## Phase 3 — JPEG input and output

Verify input decoding separately from lossy output and saved-copy verification.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **3.1 · Read JPEGs and mark PNG copies** | Recognize JPEG input by content. Demonstrate `check` and `read` on known JPEGs and embed from JPEG to PNG. Verify RGB conversion, the [rotated source example](SPEC.md#acceptance), oriented dimensions and omission of source metadata. Retest valid PNGs and the rejection of transparency and multiple frames. |
| **3.2 · Verify JPEG copies** | Accept both JPEG suffixes regardless of case. Exercise PNG and JPEG sources. Recover a live mark from a compressed file, then force a changed or missing result on reopening and distinguish it from a processing error. Preserve the completed file and report its disposition. |
| **3.3 · Phase review** | Cover all four source and destination combinations, compare saved results with a fresh inspection and rerun PNG and identifier regressions. Report the results of compression and readback checks separately. |

## Phase 4 — Watermark removal

Only `remove` requests remover weights. It needs the decoder to inspect the saved copy.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **4.1 · Exercise the remover** | Use the real model P remover on a known marked image. Confirm the remover uses its own default strength and returns a separate image. Inspect the result with the same model. Exercise missing remover weights and verify that the other commands do not load the remover. |
| **4.2 · Remove from a saved copy** | Connect `remove` to the shared writer and [saved-copy inspection](DECOMPOSITION.md#inspection-and-verification). Run on PNG and JPEG without requiring a readable source identifier. Compare the reported result with a separate `check` of the destination. Force no detection, surviving compatible and incompatible marks, and readback failures. Verify stream, status and retention in each case. |
| **4.3 · Phase review** | Verify all four commands against the complete [acceptance cases](SPEC.md#acceptance). Include the marked fixtures, independent frame evidence and real removal attempts. Aggregate outstanding milestone and phase TODOs with their dispositions in the final implementation report. |

## Phase 5 — Read statistics

Measure a single inference and compare the reported results with independent decoder observations. Use controlled packets to distinguish actual corrections from unused capacity.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **5.1 · Decoder measurements** | Verify the [statistics fields](SPEC.md#statistics-fields) on independent score vectors and real model P reads. Observe exactly one inference. Test correction counts across all four schemes, unknown and absent detections, malformed captures, repeated calls and hook cleanup. Confirm ordinary decoding works without instrumentation. |
| **5.2 · Installed command results** | Use the shared classifier to deliver the [JSON record](SPEC.md#read-statistics) from both commands. Compare default and flagged output, status, privacy, escaping and diagnostics. Install the candidate outside the checkout and check both formats, the documentation and a compressed copy. |
| **5.3 · Phase review** | Reconcile the measurements and both commands with the accepted contracts. Verify regressions, complete command documentation and release readiness. Record the phase results and aggregate any outstanding findings. |

<a id="phase-6--ecc-scheme-parity"></a>

## Phase 6 — Protected frame validation

Use the [protected prefix](spec/PAYLOAD.md#framing) for every encoding and verify the [inspection result](SPEC.md#inspection) whenever Adobe detects a watermark.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **6.1 · Protected frames** | Verify exact encoder bits and independent decoder vectors with all four schemes and five data types. Check size boundaries, bit flips, malformed fields, invalid widths, end bits, maximum text lengths, and the value offset of four bits. |
| **6.2 · Command behavior** | Verify compatible and incompatible reads, ordinary and measured output, saved-copy verification and removal. Exercise a real model P mark with unequal selectors and a valid independently checked identifier. Validate the installed CLI, examples, metadata and source release policy. |
| **6.3 · Phase review** | Check the combined implementation and current documentation against the full contract, run the regression suite and verify package readiness. Record findings and their disposition before integration. |

## Phase 7 — Protected scheme selector

Check the protected pair in [every prefix](spec/PAYLOAD.md#framing), including a disagreement in both selector bits. Require distinct typed integers under `BCH_SUPER` and `BCH_4`. Verify all three text encodings under each scheme.

| Milestone | Integrated outcome and exit evidence |
| --- | --- |
| **7.1 · Protected prefix** | Verify the exact protected selector and type mapping with independent frames. Cover the complete prefix matrix, width constraints, invalid fields and all character limits. Verify the marked fixtures with Adobe. |
| **7.2 · Inspection and saved copies** | Exercise ordinary and measured inspection, saved-copy checks and release installation. Verify real model P reads, an incompatible scheme and JPEG compression outcomes. Check examples, metadata and source distribution. |
| **7.3 · Phase review** | Review all phase interactions, run the complete regression suite, reconcile documentation and confirm readiness for integration and source publication. |

## Phase 8 — BCH validation

Use Adobe’s corrected BCH implementation for every operation. Verify the installed source and the [statistics contract](SPEC.md#statistics-fields) independently.

| Milestone | Exit |
| --- | --- |
| **8.1 · Adobe dependency** | After Phase 7, install the tested Adobe Git revision from the Python subdirectory. Check wheel metadata and provenance capture, rejected invalid packets and valid recovery under all four schemes. |
| **8.2 · Re-encoding distance** | After 8.1, verify the 96-bit distance independently for `check --stats` and `read --stats`, including nulls, incompatible frames, discrepancies and errors. Exercise ordinary commands and installed examples. |
| **8.3 · Phase review** | After both delivery reviews, reconcile current product documents and task ownership. Verify offline and live suites, static checks and source release readiness. Record the [phase review](features/004_99bf92a-bch-validation/PHASE-REPORT.md). |

## Verification and product decisions

Confirm the [component responsibilities](ARCHITECTURE.md#responsibilities-and-dependencies) and [internal types and signatures](DECOMPOSITION.md) before integrating each consumer. Implementation can refine private helpers and dependency constraints. Resolve changes to shared types or observable behavior in the owning design or contract before dependent work.

- Use pytest with independent bit patterns, controlled model responses and temporary files. Check [argument parsing](SPEC.md#invocation), streams, exit codes and suppression of model output through the CLI. Cover aliases, creation races, incomplete writes, close and reopen failures, retained files and resource cleanup on both success and failure.
- Check the [model boundary](SPEC.md#model-boundary). Require model P, error correction, binary encoding and decoding, and the detected scheme on read. Within `tmid`, only the adapter imports TrustMark. Verify that each command reuses one model instance through readback. Record the environment, dependency versions, image characteristics, scheme, applicable strength and observed recovery. Use real weights for each live demonstration and controlled responses to reproduce failure cases.
- At 1.3 compare the original and marked images. At 2.3 compare previews with the recipient's reads of `007`, `A@` and a hyphenated ID. At 3.2 and 4.2 compare the reported result with what remains detectable on disk. Record visual quality, clarity of the reported result and observed recovery separately. A surviving mark can be a valid removal outcome.

## Review and release

Before each phase, create or reconcile its GitHub label, milestones and issues. Verify their associations by readback before implementation. Each delivery milestone ends with a review of the integrated code, focused tests and regressions, blocker repair and recheck, a committed report and an updated handoff. Keep help, installation instructions, examples and limitations current with the demonstrated behavior.

Each phase ends with a dedicated review milestone containing one code review, testing and reporting task. Start it after all delivery milestones close. Review interactions across milestones, rerun the applicable acceptance and regression checks, resolve blockers and commit the phase report before closing the review milestone. Record unavailable native checks separately and limit compatibility claims to the evidence.

After review, integrate the verified phase into `main` and recheck the merged result. Match [package metadata](../../pyproject.toml) to the release version. Build and install from the exact release commit in a clean environment and exercise the installed entry point outside the checkout. Prepare release notes covering the delivered commands, dependencies and limitations. Distribute the tagged source with no separately uploaded assets.

Before tagging, verify the source, version, notes and empty attachment inventory. Exercise rejection of unexpected uploads, including a versioned filename. Correct any producer error, rebuild from the corrected published source and repeat the checks. Tag the verified release commit on `main` and publish the GitHub release with its notes. Verify the tag target, published body, asset inventory and latest release on GitHub before advancing.
