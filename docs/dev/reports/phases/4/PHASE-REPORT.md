# Phase 4 — Watermark removal

**Passed.** The v0.4.0 candidate passed the four-command acceptance suite, live removal, file safety and backward recovery checks.

Reviewed T-036 through T-043 on `phase/4-removal` from [402c5b25](https://github.com/pchemguy/TrustMarkID/commit/402c5b25d45c2b21e5e4348dee9e53fc52e93579) through [ee85c251](https://github.com/pchemguy/TrustMarkID/commit/ee85c25173627503d7635f149c2d8753fc0c3431) and the changes in this boundary task. See the [plan](../../../PLAN.md) and [task list](../../../TASKS.md).

## Code review

Reviewed the integrated CLI, model adapter, codec, file handling and tests. All operations use model P. The remover loads only on request, retains Adobe's own strength and does not require a readable source ID. Both transformations use the same exclusive writer and inspect the saved bytes with the transforming instance. All inspection failures propagate to status 3. No unresolved finding prevents release.

## Verification

The full run on the 0.4.0 source passed 236 tests including all 17 live cases. Repeated the 219 offline tests, Ruff and strict mypy. The isolated candidate recovered all five [earlier copies](../../../../../tmid/tests/fixtures/README.md), with the original types and values. The [direct remover](4.1.md) and [command review](4.2.md) include model and image provenance.

| Acceptance area | Observed result |
| --- | --- |
| Preview and validation | Every reference plan matched. Missing input paths were ignored on preview. The 76-bit ID returned 2 and identified the 75-bit maximum. |
| Typed readback | Default `acme-co` and the 0.8 dash-preserving write recovered `ACME_CO` and `ACME-CO`. ASCII6 `7` failed comparison against UInt36 `7`. |
| Inspection | A negative flag took precedence. Unsupported tags, unknown schemes and malformed frames were incompatible. Controls, including NUL, and literal backslashes produced distinct single-line output. |
| Model boundary | Capacity mismatch prevented encoding. Missing models, malformed outputs and inference failures produced processing errors. Only removal loaded its extra weights. |
| Files | Transparent and animated PNGs were rejected. EXIF rotation was applied once. Both formats preserved source bytes. Racing creation, hard links, partial writes and failed reopening were exercised. |
| Removal | Negative detections returned 0. Surviving valid and reserved frames returned 1. Completed files survived both results. Readback failure returned 3 without a detection claim. |

A final independent round trip used BCH_4 and strength 1.5 for UInt64 `68719476736` on a 512 × 512 PNG. The installed candidate read the ID, removed into JPEG at Adobe defaults, and independently confirmed `not-detected`. Reusing that path returned 3 without replacement. The [implementation report](../../IMPLEMENTATION-REPORT.md) reconciles every milestone and phase.

Checks ran on Linux with Python 3.12.16. Windows was not exercised.

TrustMark 0.9.2 and PyTorch 2.7.1 ran on CPU. Negative results describe only the inspected copies. Compatibility and detection offer no assurance of authenticity or permanent erasure.

## TODO

None.

## Next step

Integrate the phase into `main` and verify the release from the merged commit.
