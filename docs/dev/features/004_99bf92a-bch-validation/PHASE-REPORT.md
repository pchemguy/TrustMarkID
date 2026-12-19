# Phase 8 review

**Pass.** [T-064](https://github.com/pchemguy/TrustMarkID/issues/109) reviews both delivery milestones under [8.3](https://github.com/pchemguy/TrustMarkID/milestone/31). The phase uses [the tested Adobe Git source](evidence/pinned.json) with model P, binary mode and ECC. Both [8.1](8.1.md) and [8.2](8.2.md) passed and closed before the phase review.

## Verification

| Check | Result |
| --- | --- |
| `TMID_LIVE=1 python -m pytest` | 424 passed including 22 live tests on CPU. Both readers and both writers exercised. |
| `python -m pytest -m "not live"` | 402 passed on the versioned candidate. Root and `tmid/` collection both list the same 424 tests. |
| `ruff check tmid tools` and `python -m mypy` | Clean. The recorder also passed a separate strict type check. |
| Git install and package build | Source and wheel built. The installed candidate read `007` from the PNG with distance 1 and correction count 1. The integer preview selected UInt64 at 68,719,476,736. |
| Documentation | Seven JSON fields in the [CLI guide](../../../../README.md#inspecting-read-quality) and [specification](../../SPEC.md#statistics-fields). Checked task dependencies, current document owners and relative links. |
| Publication inventory | Empty directory and empty JSON list accepted. A versioned wheel name was rejected. Source only. |

## Assessment

The adapter stores the observed decisions and reads the active decoder state before constructing an independent reference packet. It preserves the exact payload even on a selector mismatch. Tests cover missing roots, artificial padding, both ignored version bits, all correction capacities, malformed references, a disagreement between counts and negative reads. CLI failures preserve stream and exit rules. No open implementation finding.

The replay validates recorded decisions without regenerating the images. [Installed examples](8.2.md) exercise real neural reads. Results apply to the tested platform and inputs. A consistent codeword can still carry an incorrect ID.
