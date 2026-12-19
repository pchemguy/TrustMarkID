# TrustMarkID implementation tasks

Use the [delivery plan](PLAN.md) and the dependencies shown below. Before starting a phase, create or reconcile its GitHub label, milestones and issues. Verify their associations by readback.

The [layout](layout.md) gives the source and test roots. When changing a module, update its paired pytest file. Keep shared fixtures in `tmid/tests/fixtures/` and temporary outputs outside the tracked tree. Update help and [README.md](../../README.md) to reflect the command contracts. Record verified setup and test commands in [AGENTS.md](../../AGENTS.md).

Use [DECOMPOSITION](DECOMPOSITION.md) for internal types and interfaces, [SPEC](SPEC.md) for observable results and the [payload contract](spec/PAYLOAD.md) for reference data. Test public behavior through `tmid`. Use controlled responses to reproduce failures. Test actual recovery separately with real weights. Record dependency versions, weights, image characteristics, applicable scheme and strength, results and evidence limits. Identify any native checks that could not run.

## Completion criteria

- **Milestone review** means reviewing the integrated code, running focused tests and regressions, repairing blockers and rechecking. Record any outstanding findings and their dispositions. Commit the named report and [handoff](HANDOFF.md) with the designated task and its checkoff. When the last delivery task owns the review, complete both in that task.
- **Phase review** starts after all delivery milestones in the phase close. Review interactions, rerun the applicable [acceptance cases](SPEC.md#acceptance), repair and recheck blockers, and commit the phase report. Include the examples and observations needed for the maintainer's [product decisions](PLAN.md#verification-and-product-decisions).
- **Release candidate** work sets the version in `pyproject.toml`, builds and installs the package in a clean environment and exercises the installed CLI outside the checkout in `test_install.py`. Prepare `RELEASE-NOTES.md` with the delivered behavior, installation and limitations. Check the empty attachment inventory independently. Verify that the check rejects an unexpected filename containing a version. After any correction, rebuild the candidate and repeat the checks.
- **After phase review and closure**, integrate into `main`, verify the merge and repeat the package and attachment checks at the exact commit to be tagged. Follow the [release procedure](PLAN.md#review-and-release) to tag that commit, publish the notes and verify the tag, body, empty attachment list and latest release. Publication follows the review task.

## Phase 1 — Numeric identifiers on PNG

- [x] Phase 1 — Numeric identifiers on PNG
    - [x] Milestone 1.1 — Preview an integer
        - [x] T-001 — Install the console entry point

            Keep `__init__.py` empty. Define `main` in `cli.py` and declare Pillow and TrustMark in the [package metadata](layout.md#build-and-test-configuration). Use `test_install.py` to verify that the wheel supplies the importable package and `tmid --help` works outside the checkout without loading TrustMark.
        - [x] T-002 — Unify test discovery and tool paths

            _Requires T-001._ Align the root pytest, coverage, mypy and Ruff settings with `tmid`. Exclude generated outputs in `.gitignore`. Compare collection, import origins, logging and warnings from the root and `tmid/`. Document the working commands for both locations.
        - [x] T-003 — Plan fixed-width integer identifiers

            _Requires T-002._ Implement the [codec values](DECOMPOSITION.md#identifier-codec) and integer `plan` in `codec.py`. Check trimming before and after stripping one matching pair of outer quotes. Reject empty and non-ASCII input. Exercise zero, the UInt36 and UInt64 boundary at 2³⁶, the UInt64 maximum and overflow including long decimal strings. Compare the exact 40- and 68-bit results with independent frames. Keep `007` out of the integer path.
        - [x] T-004 — Preview integer plans without image access

            _Requires T-003._ Expose `plan` through `operations.py` and wire `embed --dry-run` in `cli.py`. Check [invocation](SPEC.md#invocation), help and JSON with a string ID. Reject zero, negative and nonfinite `--strength` values. In the installed CLI, preview `68719476736` against a missing image and an existing `-o` path. Require UInt64, 68 bits and `BCH_4` without touching either path or importing TrustMark. Unsupported text and bad arguments exit 2.
        - [x] T-005 — Review the installed integer preview

            _Requires T-001, T-002, T-003, T-004._ Apply the milestone review to packaging, collection, integer frames and the installed dry run. Compare the largest integer in JSON with the input digits and confirm that weights are unnecessary. Commit [1.1.md](reports/phases/1/1.1.md) and the handoff.
    - [x] Milestone 1.2 — Read a known mark
        - [x] T-006 — Validate independent integer frames

            _Requires T-005._ Implement `unpack` for the unsigned type code in `codec.py` using the detected scheme. Populate `fixtures/` from the [fixed frames](spec/PAYLOAD.md#fixed-frames). Check zero, high bits, wrong widths, nonbinary data, incompatible selectors and a UInt64 frame containing a small number. Retain its declared kind.
        - [x] T-007 — Load opaque PNG images safely

            _Requires T-005._ Implement `load` and `ImageError` in `images.py`. Use temporary samples to verify content detection, single-frame RGB conversion, one application of EXIF orientation and closure of the read-only file. Reject transparent pixels, multiple frames, unreadable data and unsupported formats. Compare source bytes before and after loading.
        - [x] T-008 — Connect the model P decoder

            _Requires T-006._ Establish and record a working Adobe distribution and weights. Implement lazy `ModelP` construction, `Detection` and `ModelError` in `model_p.py`. Assert [model settings](SPEC.md#model-boundary) of `model_type="P"`, `use_ECC=True` and `loadRemover=False`. Decode with `MODE="binary"`. Map the four returned versions to schemes and unknown versions to `None`. Exercise missing models, malformed response types and inference errors. Resolve dependency incompatibilities before embedding.
        - [x] T-009 — Classify decoded images through one operation

            _Requires T-006, T-007, T-008._ Implement `inspect`, `inspect_image` and the [inspection results](DECOMPOSITION.md#inspection-and-verification) in `operations.py`. Drive the flag, version and frame combinations through controlled responses. Ignore bits on a negative flag. Classify unsupported frames as incompatible and propagate processing errors. Check cleanup on every path.
        - [x] T-010 — Read an independently marked PNG

            _Requires T-009._ Connect `read` in `cli.py`. In `test_live.py` embed known bits directly with Adobe model P in binary mode with error correction, independent of the wrapper encoder. Recover the ID with the installed CLI. Check [stream and status](SPEC.md#command-results) for a value, both no-value outcomes and processing errors. Suppress model chatter and document the limits of detection.
        - [x] T-011 — Review PNG inspection and live decoding

            _Requires T-006, T-007, T-008, T-009, T-010._ Apply the milestone review to PNG loading, the adapter and `read`. Retain a known marked sample with its origin and expected result. Confirm the live read and the failure matrix separately. Commit [1.2.md](reports/phases/1/1.2.md) and the handoff.
    - [x] Milestone 1.3 — Mark a copy
        - [x] T-012 — Encode the exact protected frame

            _Requires T-011._ Add `ModelP.encode` in `model_p.py`. Assert the plan's scheme in `encoding_type` and `MODE="binary"`. Check that `WM_STRENGTH` receives `1.5` or an override unchanged. Compare the plan length, contract capacity and Adobe `schemaCapacity()`. Require `ModelError` on a mismatch before encoding or creating a file. Check that the adapter returns a separate image.
        - [x] T-013 — Create PNG destinations exclusively

            _Requires T-011._ Implement `save_new` in `images.py`. Check case-insensitive PNG output, RGB dimensions and omitted metadata. Exercise unsupported suffixes, existing paths, source aliases and creation races. Inject write and close failures and verify [file retention](SPEC.md#image-files), resource release and enough error context to distinguish a partial file from a collision.
        - [x] T-014 — Verify the saved integer mark

            _Requires T-012, T-013._ Implement `embed` and `VerificationError` in `operations.py`. Inspect the closed and reopened file with the original model instance. Use the decoder's returned scheme even if it differs from the encoder's. Force different in-memory and reopened results. Reject mismatched kinds or values, incompatible frames and no detection. Propagate I/O and inference errors separately. Check source preservation, output disposition and image cleanup.
        - [x] T-015 — Embed and recover both integer widths

            _Requires T-014._ Connect real `embed` in `cli.py` using one plan. Check missing output, invalid strength and early input rejection. Require capacity failures to exit 3 before any write. Verify the output path and creation state in failure diagnostics. For a transparent PNG require status 3 and no new file. Require `verified` only on a matching saved ID. In `test_live.py` read each width in a fresh process and retain representative PNGs. Compare source and marked images for visible damage.
        - [x] T-016 — Prepare the numeric PNG release candidate

            _Requires T-015._ Prepare the release candidate. Verify the installed preview, embed and read example and document both integer widths. Cover the independent empty-inventory check, including rejection of an extensionless versioned upload. Place any development utility in `tools/` and document invocation, dependencies, inputs, outputs and side effects in `tools/README.md`.
        - [x] T-017 — Review verified PNG embedding

            _Requires T-012, T-013, T-014, T-015, T-016._ Apply the milestone review to the complete writer, file safety and candidate installation. Check that existing copies survive collisions and every failed save or verification reports the correct status and destination state. Commit [1.3.md](reports/phases/1/1.3.md) and the handoff.
    - [x] Milestone 1.4 — Phase review
        - [x] T-018 — Review, test and report phase 1

            _Requires T-005, T-011, T-017._ Run the phase review after 1.1–1.3 close. Repeat preview, marking and independent reading on fresh PNGs. Record recovery, visual comparisons, handling of unsupported inputs and evidence of source preservation. Commit [PHASE-REPORT.md](reports/phases/1/PHASE-REPORT.md).

## Phase 2 — Text identifiers and inspection

- [x] Phase 2 — Text identifiers and inspection
    - [x] Milestone 2.1 — Read and classify
        - [x] T-019 — Decode text frames with end bits

            _Requires T-018._ Extend `codec.py` and independent fixtures for ASCII5 and ASCII7. Check [frame validation](spec/PAYLOAD.md#reading-a-frame) for trailing `@` and NUL, missing or misaligned end bits, empty values and nonminimal valid schemes. Return the stored characters unchanged.
        - [x] T-020 — Decode ASCII6 without losing the last character

            _Requires T-018._ Extend `codec.py` for ASCII6. Keep internal spaces and the full final `001000` group in `ACME-(`. Check `007` at 40 and 61 bits, reject each nonzero partial padding bit and reject all-padding values. Verify that a valid text frame containing only digits remains text.
        - [x] T-021 — Classify marks and print stored text

            _Requires T-019, T-020._ Wire `check` and text `read` through `operations.py` and `cli.py`. Test all [inspection outcomes](SPEC.md#inspection), flag precedence, unknown versions, invalid frames and processing errors. Compare a decoded NUL with a literal `\x00` sequence. Verify one-line output, status and case preservation. Apply the milestone review, including integer fixtures. Commit [2.1.md](reports/phases/2/2.1.md) and the handoff.
    - [x] Milestone 2.2 — Preview a text ID
        - [x] T-022 — Select the stored text representation

            _Requires T-021._ Implement [text selection](spec/PAYLOAD.md#choosing-the-stored-identifier) in `codec.py`. Cover mixed case, leading zeros, signs, outer whitespace, quotes, empty and non-ASCII input. Check individual and combined preservation switches. Verify that `a-b 7` restores both separators when ASCII5 fails.
        - [x] T-023 — Frame text and select error correction

            _Requires T-022._ Complete text `plan` in `codec.py`. Write the protected prefix and character fields most significant bit first. Check the single end bit for ASCII5 and ASCII7, zero padding alone for ASCII6, counts before padding and exact final lengths. Exercise all 12 [character limits](spec/PAYLOAD.md#framing) and the next lengths. Confirm selection of the strongest fitting scheme, rejection above 75 bits and agreement with independent bit patterns.
        - [x] T-024 — Preview every reference identifier

            _Requires T-022, T-023._ Expose `--case-sensitive`, `--keep-spaces` and `--keep-dashes` in `cli.py`. Compare the installed dry-run JSON or rejection with all 11 [reference cases](spec/PAYLOAD.md#acceptance-examples). Check `--` for an ID beginning with a hyphen. Require status 2 and a diagnostic reporting 76 required bits against 75 for `012345678901` before image or model access. Apply the milestone review to selection, framing and CLI previews. Commit [2.2.md](reports/phases/2/2.2.md) and the handoff.
    - [x] Milestone 2.3 — Embed the previewed text
        - [x] T-025 — Pass the previewed text plan to the PNG writer

            _Requires T-024._ Exercise the shared plan in `cli.py` and `operations.py` for all text kinds. Confirm `acme-co` yields `ACME_CO` in 40 bits and `--keep-dashes --strength 0.8` passes `ACME-CO` in 61 bits with 46 required. Reject a saved ASCII6 `7` when UInt36 `7` was requested. Confirm invalid text cannot create a file.
        - [x] T-026 — Read text marks back with model P

            _Requires T-025._ Use `test_live.py` to compare live PNG recoveries with previews for `007`, `A@`, mixed case and hyphenated IDs. Include the 75-bit ASCII5 case. Cover all four schemes across numeric and text inputs, check each result with a fresh command and record the effect of the preservation switches.
        - [x] T-027 — Package the complete identifier set

            _Requires T-025, T-026._ Prepare the release candidate. Exercise the installed `check`, `read`, preview and embed commands, update worked examples and inspect the marked integer samples. Apply the milestone review to text writes, scheme selection and reported results. Commit [2.3.md](reports/phases/2/2.3.md) and the handoff.
    - [x] Milestone 2.4 — Phase review
        - [x] T-028 — Review, test and report phase 2

            _Requires T-021, T-024, T-027._ Run the phase review after 2.1–2.3 close. Reconcile the five kinds, four schemes, exact streams and statuses for supported commands, and independent frame and live evidence. Compare fixture reads with expectations and record any misleading preview or normalization results. Commit [PHASE-REPORT.md](reports/phases/2/PHASE-REPORT.md).

## Phase 3 — JPEG input and output

- [x] Phase 3 — JPEG input and output
    - [x] Milestone 3.1 — Read JPEGs and mark PNG copies
        - [x] T-029 — Load JPEG content and honor orientation

            _Requires T-028._ Extend `images.py` with JPEG input identified by content. Test misleading suffixes, corrupt input, RGB conversion and EXIF orientation. Regress transparent and multi-frame PNG rejection, read-only file access and cleanup.
        - [x] T-030 — Inspect marked and unmarked JPEGs

            _Requires T-029._ Exercise `check` and `read` through the shared loader in `test_live.py` and `test_cli.py`. Recover a known mark and compare the commands' results. Check negative, incompatible and failed inspections under controlled responses and repeat representative PNG reads.
        - [x] T-031 — Embed from JPEG into an oriented PNG

            _Requires T-029, T-030._ Exercise JPEG-to-PNG embedding through `operations.py` and the installed CLI. Verify the [600 × 400 rotated case](SPEC.md#acceptance) produces a 400 × 600 RGB copy without source metadata or a second rotation. Compare source bytes and independently recover the saved ID. Apply the milestone review to input handling and the lossless destination. Commit [3.1.md](reports/phases/3/3.1.md) and the handoff.
    - [x] Milestone 3.2 — Verify JPEG copies
        - [x] T-032 — Save RGB copies as JPEG

            _Requires T-031._ Extend `save_new` in `images.py` for `.jpg` and `.jpeg` in mixed case. Verify the actual format, oriented dimensions, metadata omission, exclusive creation and retained partial files. Repeat PNG and unsupported-extension checks.
        - [x] T-033 — Detect changes introduced by saving

            _Requires T-032._ Use `test_operations.py` and `test_cli.py` to force a missing, incompatible or altered result after JPEG compression despite a valid in-memory image. Verify status 1 for a failed comparison and 3 for readback or inference errors. Keep the completed file, identify the path and prevent retries or false success.
        - [x] T-034 — Recover live JPEG output from the installed CLI

            _Requires T-032, T-033._ Prepare the release candidate. With `test_live.py` demonstrate a successful read of a compressed mark and exercise both source formats. Compare fresh inspection with the reported result, record any compression losses and document the limitation. Apply the milestone review to JPEG writing, readback and PNG regressions. Commit [3.2.md](reports/phases/3/3.2.md) and the handoff.
    - [x] Milestone 3.3 — Phase review
        - [x] T-035 — Review, test and report phase 3

            _Requires T-031, T-034._ Run the phase review after 3.1 and 3.2 close. Cover all four source and destination combinations and the identifier fixtures. Report observed compression effects separately from controlled failure checks. Commit [PHASE-REPORT.md](reports/phases/3/PHASE-REPORT.md).

## Phase 4 — Watermark removal

- [x] Phase 4 — Watermark removal
    - [x] Milestone 4.1 — Exercise the remover
        - [x] T-036 — Load and call the remover only on request

            _Requires T-035._ Implement `ModelP.remove` and conditional remover loading in `model_p.py`. Verify `loadRemover=True` and the Adobe call to `remove_watermark` with its own strength default. Require a separate output image, preserve the borrowed input and check missing weights and inference failures. Confirm the other commands still work without remover weights.
        - [x] T-037 — Inspect real remover output with the same model

            _Requires T-036._ Exercise `test_live.py` with a known marked image, the model P remover and the same instance's decoder. Compare detection before and after removal and verify cleanup. Apply the milestone review to conditional loading, real model behavior and existing encode and decode calls. Commit [4.1.md](reports/phases/4/4.1.md) and the handoff.
    - [x] Milestone 4.2 — Remove from a saved copy
        - [x] T-038 — Remove into a new file and inspect the saved bytes

            _Requires T-037._ Connect `operations.py` to the common writer and `inspect_image`. Exercise removal without a readable source ID. Verify that the same instance inspects the reopened copy, including when no mark survives or a readable or incompatible mark remains. Check readback errors, source aliases, collisions, partial output and cleanup.
        - [x] T-039 — Report removal outcomes on the command line

            _Requires T-038._ Add `remove IMAGE -o OUTPUT` in `cli.py`. Reject embedding options and missing output. Verify `not-detected` with status 0 and `detected` with status 1 for either surviving mark. Require status 3 and no classification on processing failure. Check output retention and diagnostics.
        - [x] T-040 — Compare saved removal outcomes with independent checks

            _Requires T-039._ Run installed `remove` on PNG and JPEG samples in `test_live.py`. Recheck destinations with a separate `check` invocation and verify source bytes. Record surviving detections, visual differences and whether the result describes the saved copy accurately. Do not assume removal always succeeds.
        - [x] T-041 — Prepare the complete command-line release candidate

            _Requires T-040._ Prepare the release candidate. Verify installed help, documented examples for all four commands, stored identifiers, removal limits and failure diagnostics outside the checkout. Check that documentation distinguishes compatibility from authenticity and detection from guaranteed erasure.
        - [x] T-042 — Review removal and its interaction with existing commands

            _Requires T-038, T-039, T-040, T-041._ Apply the milestone review to the full removal path. Recheck file safety, ordinary startup without remover weights, live comparisons and the error matrix. Verify the candidate includes the documented commands. Commit [4.2.md](reports/phases/4/4.2.md) and the handoff.
    - [x] Milestone 4.3 — Phase review
        - [x] T-043 — Review, test and report phase 4

            _Requires T-037, T-042._ Run the phase review after 4.1 and 4.2 close. Reconcile all [system acceptance cases](SPEC.md#acceptance), the marked fixtures, independent frames, both image formats and live removal results. Include the final [IMPLEMENTATION-REPORT.md](reports/IMPLEMENTATION-REPORT.md) aggregating milestone and phase TODOs, provenance, dispositions and follow-up options. Commit [PHASE-REPORT.md](reports/phases/4/PHASE-REPORT.md).

## Phase 5 — Read statistics

- [x] Phase 5 — Read statistics
    - [x] Milestone 5.1 — Decoder measurements
        - [x] T-044 — Compute signal and correction statistics

            _Requires T-043._ Implement the immutable measurements in `model_p.py`. Use `test_model_p.py` to verify the [statistics fields](SPEC.md#statistics-fields) against independent vectors. Cover signed inputs, the final two scheme bits, interpolated percentile, zero and full correction use and malformed data.
        - [x] T-045 — Observe one real model P decode

            _Requires T-044._ Capture the raw scores and selected BCH result in `ModelP.decode_with_stats`. Verify all four scheme limits with controlled payload and BCH bit errors, negative and unknown results, missing internals and cleanup. Exercise the real decoder with `test_live.py`. Review the adapter and ordinary path and commit [5.1.md](features/001_53f6fd0-read-stats/5.1.md) and the handoff.
    - [x] Milestone 5.2 — Installed command results
        - [x] T-046 — Share classification between plain and measured reads

            _Requires T-045._ Implement `inspect_with_stats` in `operations.py` and verify the [component contracts](DECOMPOSITION.md#read-statistics) in `test_operations.py`. Check flag precedence, incompatible frames with known and unknown schemes, typed matches, one model and cleanup on failure. Preserve saved-copy inspection.
        - [x] T-047 — Report statistics from check and read

            _Requires T-046._ Expose `--stats` in `cli.py` and help. In `test_cli.py` compare both [result shapes](SPEC.md#read-statistics), all statuses and streams, escaping, large integers and option placement. Reject the option on writers. Recheck ordinary output.
        - [x] T-048 — Verify installed statistics on saved images

            _Requires T-047._ Prepare the release candidate and document the statistics fields. Verify help and diagnostics in `test_install.py` and compare measured and ordinary reads of real PNG and JPEG samples in `test_live.py`. Include a compressed copy, distinguish a negative from zero corrections and exercise an isolated install. Review both commands and commit [5.2.md](features/001_53f6fd0-read-stats/5.2.md) and the handoff.
    - [x] Milestone 5.3 — Phase review
        - [x] T-049 — Review, test and report phase 5

            _Requires T-045, T-048._ After both delivery milestones close, review the [phase exits](PLAN.md#phase-5--read-statistics). Recheck the entire CLI, all statistics fields, default behavior and release readiness. Incorporate the accepted feature into the current documents, reconcile the task owners and link the supporting review evidence. Commit [PHASE-REPORT.md](features/001_53f6fd0-read-stats/PHASE-REPORT.md), [IMPLEMENTATION-REPORT.md](features/001_53f6fd0-read-stats/IMPLEMENTATION-REPORT.md) and the handoff.

<a id="phase-6--ecc-scheme-parity"></a>

## Phase 6 — Protected frame validation

- [x] Phase 6 — Protected frame validation
    - [x] Milestone 6.1 — Protected frames
        - [x] T-050 — Encode and validate the protected prefix

            _Requires T-049._ Implement the [protected prefix](spec/PAYLOAD.md#framing) in `codec.py`. Check the type codes and selector map, count four bits before choosing the scheme, and validate the protected selector on read. Verify fixed integer and text vectors, widths, limits and padding in `test_codec.py` and `fixtures/integers.json`.
        - [x] T-051 — Exercise independent protected frame vectors

            _Requires T-050._ Test matching and mismatched selectors for all schemes and supported type widths. Check width constraints, selector pairs and error boundaries independently of the implementation. Review the codec, run regressions and commit [6.1.md](features/002_4b1d977-scheme-parity/6.1.md) with the handoff.
    - [x] Milestone 6.2 — Command behavior
        - [x] T-052 — Verify reader and writer inspection outcomes

            _Requires T-051._ Check the [classification contract](SPEC.md#inspection) through `test_operations.py` and `test_cli.py`. Cover ordinary and measured commands, privacy, the detected scheme, failure precedence and saved-copy outcomes for both writers. Repair any defects in the responsible layer.
        - [x] T-053 — Validate installed frame checks and document the format

            _Requires T-052._ Exercise model P on a selector mismatch and valid marks with the installed CLI in `test_live.py`. Check preview and readback, exact frames and image retention. Keep fixtures, README, version metadata and release notes consistent with the binary format. Install the source candidate, review both readers and writers and commit [6.2.md](features/002_4b1d977-scheme-parity/6.2.md) with the handoff.
    - [x] Milestone 6.3 — Phase review
        - [x] T-054 — Review, test and report phase 6

            _Requires T-051, T-053._ After the delivery milestones close, review all [phase exits](PLAN.md#phase-6--protected-frame-validation). Incorporate the current design, run full regressions, check examples and release readiness, record dispositions and commit [PHASE-REPORT.md](features/002_4b1d977-scheme-parity/PHASE-REPORT.md), [IMPLEMENTATION-REPORT.md](features/002_4b1d977-scheme-parity/IMPLEMENTATION-REPORT.md) and the handoff.

## Phase 7 — Protected scheme selector

- [x] Phase 7 — Protected scheme selector
    - [x] Milestone 7.1 — Protected prefix
        - [x] T-055 — Encode and validate the protected scheme and type codes

            _Requires T-054._ Implement the [protected prefix](spec/PAYLOAD.md#framing) in `codec.py` with distinct typed integers. Use independently specified frame expectations and the exact detected width. Align the format-dependent tests and fixtures, including the two `007` images. Check raw Adobe payloads, the integer boundaries and offline regressions.
        - [x] T-056 — Verify the complete selector and type matrix

            _Requires T-055._ Exercise all matching and nonmatching selectors, invalid integer widths, high-bit errors and text field boundaries in `test_codec.py`. Review both directions and the fixtures. Record the review and checks in [7.1.md](features/003_3db9529-sstt/7.1.md) and the handoff.
    - [x] Milestone 7.2 — Inspection and saved copies
        - [x] T-057 — Test scheme mismatches through readers and writers

            _Requires T-056._ Verify [the classification rules](SPEC.md#inspection) through the CLI and operation tests. Check both selector bits flipping, measured and plain results, negative detection, ID suppression, saved-copy rejection and retention. Resolve any failure in its owning layer.
        - [x] T-058 — Verify the installed format and document the command results

            _Requires T-057._ Use live model P and a clean installation to check valid and mismatched frames, JPEG readback and the command examples. Verify the README tables, candidate metadata, notes and source-only inventory. Commit the [command review](features/003_3db9529-sstt/7.2.md) and handoff.
    - [x] Milestone 7.3 — Phase review
        - [x] T-059 — Review, test and report phase 7

            _Requires T-056, T-058._ Review all [phase outcomes](PLAN.md#phase-7--protected-scheme-selector) after the delivery milestones close. Reconcile the design and examples, verify packaging and run the full suite. Commit [PHASE-REPORT.md](features/003_3db9529-sstt/PHASE-REPORT.md), [IMPLEMENTATION-REPORT.md](features/003_3db9529-sstt/IMPLEMENTATION-REPORT.md) and the handoff.

## Phase 8 — BCH validation

- [x] Phase 8 — BCH validation
    - [x] Milestone 8.1 — Adobe dependency
        - [x] T-060 — Pin Adobe TrustMark and record experiment revisions

            _Requires T-059._ Declare the tested Adobe Git revision and subdirectory, enable building the direct requirement, and add the experiment record utility. Test wheel metadata, full Git identity, rejection of ambiguous sources, side effects and script status. Document installation and experiment usage.
        - [x] T-061 — Verify corrected BCH decoding and review provenance

            _Requires T-060._ Exercise known false detections from the replay and valid controls with the real decoder. Verify recorded metadata against an actual Git install and inspect packaging and tool boundaries. Review the dependency and commit [8.1.md](features/004_99bf92a-bch-validation/8.1.md) with the handoff.
    - [x] Milestone 8.2 — Re-encoding distance
        - [x] T-062 — Measure and expose the protected re-encoding distance

            _Requires T-061._ Implement the nullable distance in the model adapter and both measured commands. Test exact protected positions, all schemes, a disagreement, exclusions, malformed references, hook lifetime, unknown and incompatible packets, plain calls and command output. Retain the existing correction accounting.
        - [x] T-063 — Verify the installed statistics and document interpretation

            _Requires T-062._ Independently compare measured results for live model P, actual BCH corrections, both installed commands and negative reads. Review examples, errors and ordinary behavior. Document the field, limits and interpretation. Commit [8.2.md](features/004_99bf92a-bch-validation/8.2.md) and the handoff.
    - [x] Milestone 8.3 — Phase review
        - [x] T-064 — Review, test and report phase 8

            _Requires T-061, T-063._ After both delivery reviews close, reconcile the product documents and main checklist. Verify offline and live suites, lint, types, package artifacts, release readiness and source-only delivery. Record the [phase review](features/004_99bf92a-bch-validation/PHASE-REPORT.md), [campaign report](features/004_99bf92a-bch-validation/IMPLEMENTATION-REPORT.md), incorporated evidence and handoff.
