# Protected selector preparation

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-7--protected-scheme-selector) alone controls product tasks.

## Identity and scope

Campaign `003_3db9529` is based on [main at 3db9529a](https://github.com/pchemguy/TrustMarkID/commit/3db9529a584e12ca124c9bd6f1733831a94a9c61). The preparation branch is `design-docs/003_3db9529-sstt`. The implementation branch `feature/003_3db9529-sstt` starts at the verified preparation merge on `main`. Both integrate into `main`.

The maintainer specifies the two-bit scheme copy followed by the two-bit type code, with integer width determined by the scheme. Only `sstt` decoding is in scope. The maintainer delegates the full campaign, including document decisions and implementation, in one autonomous pass (`autodoc/onepass`) through publication. Strict scope applies. Product documents describe the supported design.

## Controls

[Preparation tracking](https://github.com/pchemguy/TrustMarkID/milestone/24) covers nine documentation tasks. [FEATURE_DOCS_TASKS.md](FEATURE_DOCS_TASKS.md) owns their status. [HANDOFF.md](../../HANDOFF.md) records the execution boundary. The governing inputs are the [brief](../../PROJECT.md), [architecture](../../ARCHITECTURE.md), [components](../../DECOMPOSITION.md), [contract](../../SPEC.md), [payload rules](../../spec/PAYLOAD.md), [delivery plan](../../PLAN.md), [layout](../../layout.md) and [implementation tasks](../../TASKS.md). No parallel work or document decision is pending.

## Decisions and evidence

### FDOCS-001 · [#82](https://github.com/pchemguy/TrustMarkID/issues/82)

Verified the main release, published tree and branch ownership, the clean checkout and the nine preparation issue associations. The existing disclosure and logging setup applies. The scope covers the exact selector, four type codes, image fixtures and measured inspection.

### FDOCS-002 · [#83](https://github.com/pchemguy/TrustMarkID/issues/83)

Accepted under the maintainer's autonomous direction. The protected copy must agree exactly with the detected scheme. Four codes identify three text alphabets and one unsigned family. The scheme supplies the integer width. The four-bit count includes both pairs.

Reviewed [FEATURE.md](FEATURE.md) `086177330052c31ead144290f60ce511dae076b4`.

### FDOCS-003 · [#84](https://github.com/pchemguy/TrustMarkID/issues/84)

The codec owns selector comparison and field interpretation. The adapter reports the independently detected scheme. Each command uses shared classification. The delegated review confirms that a detected mismatch withholds the ID and preserves available BCH measurements.

Reviewed [FEATURE_ARCHITECTURE.md](FEATURE_ARCHITECTURE.md) `2b9f1795a8b851c31bd425dad5dbd5b5c65dd8f9`, [ARCHITECTURE.md](../../ARCHITECTURE.md) `c8cfa8ad059590bf834063df33aa4d6cbb41c690`.

### FDOCS-004 · [#85](https://github.com/pchemguy/TrustMarkID/issues/85)

Accepted the component design. The four wire codes represent five distinct typed identifiers, so a shared integer code must preserve distinct UInt36 and UInt64 identities. Validation precedes dispatch. Keep error handling and statistics at their existing component boundaries.

Reviewed [FEATURE_DECOMPOSITION.md](FEATURE_DECOMPOSITION.md) `3add7b39ea6279324ec224495df9ded8eac99fad`, [DECOMPOSITION.md](../../DECOMPOSITION.md) `44c488200af5d33437a507dccc84d451ef1f3176`.

### FDOCS-005 · [#86](https://github.com/pchemguy/TrustMarkID/issues/86)

The delegated review accepts the full 16-entry matrix, all three mismatch masks and strict classification. Verified the boundary hex values and unchanged four-bit offset independently. The specification review has no unresolved finding.

Reviewed [FEATURE-SPEC.md](FEATURE-SPEC.md) `81eec845ebce54226db4a058a6f09b735a25e66f`, [FEATURE-SPEC-REVIEW-REPORT.md](FEATURE-SPEC-REVIEW-REPORT.md) `bb31402f0505abd4911b3a20b03b659790ae9167`.

### FDOCS-006 · [#87](https://github.com/pchemguy/TrustMarkID/issues/87)

Accepted one delivery phase for protected selectors, with exact codec vectors and installed command outcomes as separate exits. A dedicated review ties the two together.

Reviewed [FEATURE-PLAN.md](FEATURE-PLAN.md) `1d1434b80dd9386a0222cba600a8d2ff50e01679`, [FEATURE-PLAN-REVIEW-REPORT.md](FEATURE-PLAN-REVIEW-REPORT.md) `6600f13d5820458c4961a39714a46777c80faa7e`.

### FDOCS-007 · [#88](https://github.com/pchemguy/TrustMarkID/issues/88)

The main layout assigns all required responsibilities and tests. Reuse that allocation and name both protected selector bits explicitly in its codec description. The combined review confirms coverage and no outstanding issue.

Reviewed [layout.md](../../layout.md) `39db591b1b1be6a45fb1a42d2a82c90025008eb5`, [FEATURE-PLAN-REVIEW-REPORT.md](FEATURE-PLAN-REVIEW-REPORT.md) `86cb928fccb50823ab85b2b9f53a6ee5b7e38560`.

### FDOCS-008 · [#89](https://github.com/pchemguy/TrustMarkID/issues/89)

The delegated task review accepts five unique tasks. T-056 and T-058 own the delivery reviews and T-059 owns the dedicated phase review. T-054 is complete and the phase dependencies are acyclic.

Reviewed [FEATURE-TASKS.md](FEATURE-TASKS.md) `5261e968cf26d8f366b2cada97c911cac4bcc042`, [FEATURE-TASKS-REVIEW-REPORT.md](FEATURE-TASKS-REVIEW-REPORT.md) `abdb0f1fe87c8b8b17b5e10eee4e60ed0f6de085`.

### FDOCS-009 · [#90](https://github.com/pchemguy/TrustMarkID/issues/90)

The complete package passes review. Every design decision has an owner, including the protected copy, integer widths, negative flag precedence, saved images, CLI measurements and publication checks. Implementation depends on preparation integration and verified phase tracking.

Reviewed [FEATURE-QC-REPORT.md](FEATURE-QC-REPORT.md) `14db59b14a035b2eae2830d6ff012ee225201b6f`.
