# Phase 6 — ECC scheme parity

**Passed.** All 333 tests passed, including 20 real Adobe cases. The installed candidate, documentation examples, static checks and source release checks passed.

Scope on `feature/002_4b1d977-scheme-parity` covers T-050 through T-054. The [plan](https://github.com/pchemguy/TrustMarkID/blob/7909ec7fbc34b5900823c26f01035e1a29c06fd1/docs/dev/FEATURE-PLAN.md) defines the checks. Reviewed [829c6b74](https://github.com/pchemguy/TrustMarkID/commit/829c6b74d2bb7e32afef2fa75201013e51134c9c) through [68646ef1](https://github.com/pchemguy/TrustMarkID/commit/68646ef1c8afec7ed523c55a37383072d9b2d7d9) and the work in this task.

## Code review

Reviewed the [codec](../../../../tmid/src/tmid/codec.py), the classification path and the installed command against the [payload contract](../../spec/PAYLOAD.md) and [inspection rules](../../SPEC.md#inspection). Scheme selection counts four prefix bits. Parity is computed from the final two version bits for the named scheme. Decoding checks syntax, exact length, parity, type and value in order. There is no retry. The shared classifier handles invalid frames, so the model adapter and command contracts need no separate parity path. The design, examples and layout describe these responsibilities directly.

## Verification

Ruff formatting and lint, strict mypy and the live pytest run passed. Both working directories collect the same 333 tests. The complete suite took 481.28 seconds. Independent checks covered 11 specification inputs, eight fixed frames, five README bit tables, partial groups, scheme and character capacities, and 24 controlled CLI mismatch outcomes. The [installed candidate](6.2.md) passed outside the source tree. The release checker accepted an empty inventory and rejected all 38 attachment cases.

Tests ran on Linux with Python 3.12.16. Windows and GPU execution were outside the tested environment. The model P checks used TrustMark 0.9.2 and PyTorch 2.7.1 on CPU. Tests can establish the documented outcomes for these inputs. They cannot guarantee watermark recovery, removal or authenticity.

## TODO

None.

## Next step

Close the review milestone, reconcile the task owner, archive the package, integrate on main and verify the exact release.
