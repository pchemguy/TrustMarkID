# Phase 7 — Protected scheme selector

**Passed.** All 389 tests passed, including 21 live cases. Static checks, independent format checks and the installed candidate passed.

Scope on `feature/003_3db9529-sstt` covers T-055 through T-059. The [plan](https://github.com/pchemguy/TrustMarkID/blob/9e5c9f453de7a65bfd1bb0e8edabe616dfa97dbf/docs/dev/FEATURE-PLAN.md) defines the checks. Reviewed [9b84d603](https://github.com/pchemguy/TrustMarkID/commit/9b84d603b118be3be1752c781ddb274b8605e9b8) through [5fc35f2f](https://github.com/pchemguy/TrustMarkID/commit/5fc35f2f5684a0a572d869eeae29c27ab429d209) and the work in this task.

## Code review

The [codec](../../../../tmid/src/tmid/codec.py) counts four prefix bits and selects the strongest scheme that fits. It writes the full selector before the type code. The detected scheme controls both validation and integer width. UInt36 and UInt64 have distinct enum identities. All four type codes are assigned. Invalid widths produce a payload error. Both reader modes and saved-copy verification use the same classifier. No alternate parsing, automatic repair or scheme search occurs.

## Verification

The live pytest run took 511.59 seconds. Both collection roots select the same 389 tests. Ruff formatting, lint, strict mypy and the release inventory gate pass. The isolated installation passed all 24 controlled command outcomes. Independent checks covered 2,053 integer encodings, 896 text fields across the four schemes and 2,688 rejected selector mismatches. The five complete README payloads, all 11 specification examples and eight fixed frames agree with the code. The [implementation report](IMPLEMENTATION-REPORT.md) records the JPEG observations.

Tests ran on Linux with Python 3.12.16. Windows and GPU execution were outside the tested environment. TrustMark 0.9.2 with model P and PyTorch 2.7.1 ran on CPU. Matching selectors cannot establish authenticity. Publication verification follows the [release procedure](../../PLAN.md#review-and-release).

## TODO

None.

## Next step

Close the review milestone, reconcile the task owner, archive the package, integrate on main and verify the exact release.
