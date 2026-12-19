# Agent instructions

## Specification-driven development

This project uses the SDD Manager plugin for specification-driven development. If not already in the context, load `PLUGIN.md` from installed location or from `.agents/plugins/sdd-manager/PLUGIN.md` and the coordinator skill entry it references. If neither source is available, report the missing plugin before dependent workflow work.

**Follow the applicable SDD Manager workflows, including human checkpoints, Git publication and integration, and the tracking policy below.**

## Initialization

Execute the [skill and plugin discovery protocol](SKILL_DISCOVERY_PROTOCOL.md).

## Windows shell

On **Windows execution hosts only**, follow [WINDOWS_SHELL_POLICY.md](.agents/plugins/sdd-manager/assets/WINDOWS_SHELL_POLICY.md): CMD syntax, unavailable PowerShell/pwsh, temporary files for script text and shell operations, and the documented tool probe/recovery. This repository policy is independent of the plugin.

## Browser development

When developing or testing browser-based applications or browser extensions, follow [BROWSER_DEV_POLICY.md](.agents/plugins/sdd-manager/assets/BROWSER_DEV_POLICY.md). Prioritize Chromium and include Firefox by default; project documents may specify other choices. Use dedicated, isolated environments.

## Environment diagnostics

When Playwright is selected, follow [Playwright environment guidance](.agents/plugins/sdd-manager/assets/playwright.md) before dependent setup and execution, and when provisioning or browser runtime blocks required checks.

When a Vite-served module worker fails to start, especially from a linked Windows checkout or with an HTML entry response, follow [Vite worker-loading diagnostics](.agents/plugins/sdd-manager/assets/vite-worker-loading.md). Diagnose the loading stage before applying a workaround; this guidance does not apply to every SQLite or worker failure.

## Workflow continuity

For continuation, read `docs/dev/HANDOFF.md` and use `sdd-manage`'s continuity subworkflow to reconstruct later work from current development records and Git. The handoff describes a checkpoint, not necessarily the branch tip. At startup, inspect unfinished workflow branches against their recorded parents and request the continuation branch unless already selected. Preserve the recovered scope, approvals and stopping boundary.

## Human checkpoints

Present each necessary development-document proposal and its selected artifacts with concise substantive analysis and pause for acceptance before dependent work. Model/API-design artifacts share the decomposition checkpoint; contract artifacts share specification, without additional documentation tasks or approval rounds. Honor the user's requested implementation range and stop when it is complete.

The user may explicitly preapprove future checkpoints at any time. Retain the scope and conditions of that decision, including after interruption; do not repeat a covered approval request. Preapproval does not waive QC, resolve blockers or expand the authorized implementation range.

## Commits and publication

Keep each task's verified result, required evidence and completion checkbox in the same commit. Push every owned commit and verify remote containment before further work or another commit, unless the user explicitly directs local-only or deferred publication.

Use SDD Manager's integration procedure at the authorized complete boundary.

## GitHub tracking

Enable and maintain GitHub tracking for documentation preparation and implementation **by default**. The user may disable tracking, select local-only work or choose another supported backend. Preserve an established choice through interruptions and access failures; copying this template does not reset it.

Follow `sdd-manage`'s preparation and phase-activation workflows for required tracking readiness and lifecycle updates. Reconcile uncertain effects before retrying and report unmet prerequisites before dependent work.

## Project guidance

TrustMarkID wraps Adobe TrustMark model P. See the [brief](docs/dev/PROJECT.md), [architecture](docs/dev/ARCHITECTURE.md), [component design](docs/dev/DECOMPOSITION.md), [specification](docs/dev/SPEC.md), [plan](docs/dev/PLAN.md), [layout](docs/dev/layout.md) and [implementation tasks](docs/dev/TASKS.md). Check [decisions](docs/dev/DOCS_PREPARATION.md), the [documentation checklist](docs/dev/DOCS_TASKS.md) and nested instructions before editing.

[pyproject.toml](pyproject.toml) declares Python 3.11+, `tmid.cli:main`, package `tmid/src/tmid/` and tests `tmid/tests/`. With the development dependencies installed, run `python -m pytest` from the root or `tmid/`. Set `TMID_LIVE=1` to include Adobe inference and allow model downloads. Run `ruff check tmid` and `mypy` at the root. Place development utilities in `tools/` and document each tool's purpose, invocation, dependencies, inputs, outputs and side effects.

Document the current feature set and design directly. Keep development records separate from product guidance. Verify the [`sstt` prefix](docs/dev/spec/PAYLOAD.md#framing) against independent vectors for every ECC scheme. Keep integer width tied to the detected scheme.

Keep `--stats` opt-in. When changing TrustMark or PyTorch versions, use the live tests in `tmid/tests/test_live.py` to verify score capture and BCH correction counts for all four schemes. Before each TrustMark experiment, [record the installed Git commit](tools/README.md#recording-the-installed-trustmark-revision) with the run results.

Use the GitHub connector for supported operations and the GitHub API or CLI with a separately configured token for the rest. Keep credentials out of repository files and logs. Publish a tagged GitHub release with notes after each verified, integrated implementation phase.
