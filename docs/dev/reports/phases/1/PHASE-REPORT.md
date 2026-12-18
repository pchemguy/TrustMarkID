# Phase 1 — Numeric identifiers on PNG

**Passed.** Preview, exclusive PNG embedding and typed recovery of unsigned numeric IDs passed for v0.1.0.

Reviewed T-001 through T-018 on `phase/1-numeric-png` from [877294ad](https://github.com/pchemguy/TrustMarkID/commit/877294ad5e32b02a7794cfbbe52224e65c663beb) through [c68851fd](https://github.com/pchemguy/TrustMarkID/commit/c68851fd1bbcbf88906046f44dd81767267a05cb) and the changes in this boundary task. See the [plan](../../../PLAN.md) and [task list](../../../TASKS.md).

## Code review

Reviewed parsing through verification, including the independent frame checks and the distinction between an incompatible mark and a processing failure. All three delivery reviews passed. No unresolved finding prevents numeric PNG use.

## Verification

The 110-test run with Adobe inference enabled passed. Repeated the offline suite, Ruff and mypy. In a clean installation, previewed, embedded and read 18446744073709551615 on a fresh 640 × 480 synthetic PNG. The read matched every digit and a byte comparison confirmed that the source was unchanged. Verified both [integer widths](1.3.md), an [independent Adobe mark](1.2.md) and [preview without weights](1.1.md).

Checks ran on Linux with Python 3.12.16. Windows was not exercised.

The 512 × 512 charts retained clear edges with slight color shifts. The 640 × 480 sample used BCH_4. All live embeddings used model P at strength 1.5. Text identifiers, JPEG and removal are scheduled later.

## TODO

None.

## Next step

Integrate the phase into `main` and verify the release from the merged commit.
