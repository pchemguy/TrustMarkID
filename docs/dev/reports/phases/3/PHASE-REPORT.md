# Phase 3 — JPEG input and output

**Passed.** The v0.3.0 candidate passed all four PNG and JPEG routes with independent readback and backward compatibility.

Reviewed T-029 through T-035 on `phase/3-jpeg` from [d47d7249](https://github.com/pchemguy/TrustMarkID/commit/d47d7249043d786ff67600ab33a97d257447e431) through [1c0e18bd](https://github.com/pchemguy/TrustMarkID/commit/1c0e18bd81a8136d1861276fba3d27dc8c8a0a49) and the changes in this boundary task. See the [plan](../../../PLAN.md) and [task list](../../../TASKS.md).

## Code review

Reviewed the format allowlist, EXIF transpose, RGB conversion, exclusive writer and the use of the detected scheme after compression. The two milestone reviews confirmed that the saved-file comparison applies equally to both formats. No blocking findings.

## Verification

All 201 offline tests, Ruff and strict mypy passed. An isolated 0.3.0 installation with TrustMark 0.9.2 P on CPU marked 512 × 512 charts with `007` at strength 1.5 using BCH_SUPER. Every source retained its bytes.

| Input | Output | Embed | Check | Read |
| --- | --- | --- | --- | --- |
| PNG | PNG | verified | compatible | `007` |
| JPEG | PNG | verified | compatible | `007` |
| PNG | JPEG | verified | compatible | `007` |
| JPEG | JPEG | verified | compatible | `007` |

[Input testing](3.1.md) confirmed the rotated 600 × 400 JPEG and the Adobe fixture. [Output testing](3.2.md) included fresh processes reading compressed copies. All marks survived in these samples. The earlier UInt36 and UInt64 boundary samples, the independent 42 and the ASCII6 PNG retained their types and values.

Controlled failures were separate. Lost or changed marks and incompatible frames produced status 1. Inference and readback failures produced status 3. The completed copies remained available and no failure printed success.

Checks ran on Linux with Python 3.12.16. Windows was not exercised.

JPEG uses quality 95 and 4:4:4. Success on these charts gives no guarantee for a different photo or subsequent compression.

## TODO

None.

## Next step

Integrate the phase into `main` and verify the release from the merged commit.
