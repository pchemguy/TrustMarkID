# TrustMarkID plan and layout review

## Current gate

**Ready.** Six verification scopes cover the supported commands, data types and file formats. Each of the 20 milestones has a defined outcome and review owner.

## Checks and disposition

- The [plan](PLAN.md) covers integer and text boundaries, saved PNG and JPEG inspection, removal, read measurements and scheme parity. The [layout](layout.md) assigns the prefix and scheme choice to the codec. The adapter maps the detected scheme and the shared classifier handles `PayloadError`.
- Independent Adobe frames and deliberately malformed inputs complement round trips. The CLI tests distinguish output streams and exit codes. The installed checks compare both boundary integers, a BCH-positive parity mismatch and preservation of the source.
- Test collection from the repository root and `tmid/` yields the same 333 cases. The package uses the root build configuration. Release checks require the exact source installation and an empty attachment inventory.
- Each delivery review has code and test evidence. The dedicated phase review covers their interaction and publication readiness. No open finding.

## Reviewed inputs

| Document | Git blob |
| --- | --- |
| [SPEC.md](SPEC.md) | `e501baa9a52e6ff86bf477eb3e114b315582caac` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `b105054760f7078aed53bfb9435320747fb8ba16` |
| [SPEC-REVIEW-REPORT.md](SPEC-REVIEW-REPORT.md) | `fe5bd072c14a340085648d57f23084d2aef62d90` |
| [PLAN.md](PLAN.md) | `41e2592e7f88bc230556f07208dc7c7e22e64d2d` |
| [layout.md](layout.md) | `39db591b1b1be6a45fb1a42d2a82c90025008eb5` |
| [../../pyproject.toml](../../pyproject.toml) | `23b004dd05ea2f4336f3a7c96155ae1b93865c3e` |
