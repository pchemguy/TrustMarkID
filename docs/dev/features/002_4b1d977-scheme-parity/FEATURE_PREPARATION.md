# Scheme parity preparation

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-6--ecc-scheme-parity) alone controls product tasks.

## Scope and control

Campaign `002_4b1d977` starts on [main at 4b1d977c278a18332dda6c3e0a677a6d72f4b25c](https://github.com/pchemguy/TrustMarkID/commit/4b1d977c278a18332dda6c3e0a677a6d72f4b25c). Preparation runs on `design-docs/002_4b1d977-scheme-parity`. Implementation runs on `feature/002_4b1d977-scheme-parity` from the verified preparation merge. Both target `main`. Active sources are the FEATURE documents in `docs/dev/`. The [preparation checklist](FEATURE_DOCS_TASKS.md) owns nine documentation tasks. Reserve `docs/dev/features/002_4b1d977-scheme-parity/` for reports and archive.

The maintainer requested the XOR of the two significant Adobe version bits in the protected prefix, with the low three bits identifying the type. Only the specified prefix is accepted. Documentation describes the supported behavior and design. The maintainer delegated all stages from the brief through implementation, including reviews, package checks and publication. This is a single autonomous pass. The decisions here are delegated assessments, not individual human signoffs. Stop at verified v0.6.0 publication.

[Milestone 20](https://github.com/pchemguy/TrustMarkID/milestone/20) and all nine issue associations were verified before repository writes. Preparation and product tracking are separate. The main brief, architecture, component design, payload specification, plan, layout and task list at the pinned baseline govern retained behavior. No additional manual log setup is needed.

## Decisions and verification

### FDOCS-001 · [#68](https://github.com/pchemguy/TrustMarkID/issues/68)

Verified the [campaign prerequisites](https://github.com/pchemguy/TrustMarkID/blob/7909ec7fbc34b5900823c26f01035e1a29c06fd1/docs/dev/FEATURE_PREPARATION.md), clean worktree, task dependencies and publication state. GitHub milestone 20 contains the nine qualified issues #68–76. The separate provenance setup remains in place. The delegated scope covers the brief through verified release.

Reviewed [PROJECT.md](../../PROJECT.md) `cb65e77652a420be90b296c630f1f5360556d4d4`, [ARCHITECTURE.md](../../ARCHITECTURE.md) `f0e50c6410353b6944473b2c39bb887f63fa584e`, [DECOMPOSITION.md](../../DECOMPOSITION.md) `7967e716e75aee2498f39f44fd74ed209448c1a3`, [SPEC.md](../../SPEC.md) `1be5570adfe53e2c244f52273380b7807003de3e`, [PAYLOAD.md](../../spec/PAYLOAD.md) `99151d297c23412faea72fbe5972fdac40ed39b6`, [PLAN.md](../../PLAN.md) `ae239f4a9cc93abab387f4095d25b57da5429091`, [layout.md](../../layout.md) `333c280fe7986ec64b446c92f6f19858212a6dc0`, [TASKS.md](../../TASKS.md) `d8b92e231fd39a61a641d02208147efdba26d644`.

### FDOCS-002 · [#69](https://github.com/pchemguy/TrustMarkID/issues/69)

Accepted the feature brief under the maintainer's explicit delegation. The protected bit checks the two unprotected scheme decisions after Adobe decoding. A disagreement suppresses the ID without discarding detection or observed statistics. The prefix remains four bits, avoiding a capacity tradeoff. No compatibility exception is authorized.

Reviewed [FEATURE.md](FEATURE.md) `bc2fd000f2ba345aba56d37628e25e5269507174`, [PROJECT.md](../../PROJECT.md) `cb65e77652a420be90b296c630f1f5360556d4d4`, [PAYLOAD.md](../../spec/PAYLOAD.md) `99151d297c23412faea72fbe5972fdac40ed39b6`.

### FDOCS-003 · [#70](https://github.com/pchemguy/TrustMarkID/issues/70)

Accepted reuse of the architecture. The codec owns frame construction and validation. The existing adapter already translates the detected version to a named scheme, and inspection already maps a payload failure to incompatible. No second model call, trust boundary or service is warranted. The current architecture text will specify the prefix in the encoding and inspection sections.

Reviewed [ARCHITECTURE.md](../../ARCHITECTURE.md) `f0e50c6410353b6944473b2c39bb887f63fa584e`, [FEATURE.md](FEATURE.md) `bc2fd000f2ba345aba56d37628e25e5269507174`.

### FDOCS-004 · [#71](https://github.com/pchemguy/TrustMarkID/issues/71)

Accepted the component design. Use explicit scheme selectors and one pure XOR helper for both directions. The low three bits select Kind and the value starts at offset four. The adapter remains the sole owner of Adobe interaction. Production changes fit in the codec.

Reviewed [FEATURE_DECOMPOSITION.md](FEATURE_DECOMPOSITION.md) `2b3f88c6a44fde48a0ed30451ded76f44e3fade2`, [DECOMPOSITION.md](../../DECOMPOSITION.md) `7967e716e75aee2498f39f44fd74ed209448c1a3`.

### FDOCS-005 · [#72](https://github.com/pchemguy/TrustMarkID/issues/72)

Accepted the reviewed scheme table, exact frame rules, negative precedence and command outcomes. The parity comparison is mandatory on every known positive result. No extra confidence metric or validation switch is specified. Verified the two independent integer examples and the ASCII6 prefix matrix.

Reviewed [FEATURE-SPEC.md](FEATURE-SPEC.md) `3800f65468d843898541a462efeb5a88adcc9151`, [FEATURE-SPEC-REVIEW-REPORT.md](FEATURE-SPEC-REVIEW-REPORT.md) `b5334b117ebbfada8782466e2e198d6911e0c676`.

### FDOCS-006 · [#73](https://github.com/pchemguy/TrustMarkID/issues/73)

Accepted a single phase 6 with two delivery milestones and one dedicated phase review. The order allows independent bit checks before end-to-end command and model observations. The package version is 0.6.0.

Reviewed [FEATURE-PLAN.md](FEATURE-PLAN.md) `8f0c4f39c552220c7d33a6bf382b6edd298dd51f`, [FEATURE-PLAN-REVIEW-REPORT.md](FEATURE-PLAN-REVIEW-REPORT.md) `48ee900e4d58b57414501c59e8afd6033f6e4885`.

### FDOCS-007 · [#74](https://github.com/pchemguy/TrustMarkID/issues/74)

Accepted the existing layout and combined plan review. The codec, paired pytest modules, fixture manifest and command examples have defined owners. The CLI and adapter already carry the inputs needed by the codec.

Reviewed [layout.md](../../layout.md) `333c280fe7986ec64b446c92f6f19858212a6dc0`, [FEATURE-PLAN-REVIEW-REPORT.md](FEATURE-PLAN-REVIEW-REPORT.md) `4cb5d37147b32f6165d0e7386900d28cfe04c99b`.

### FDOCS-008 · [#75](https://github.com/pchemguy/TrustMarkID/issues/75)

Accepted tasks T-050 through T-054 with two folded delivery reviews and the required single-task phase review. Confirmed the dependency on completed T-049, unique report placement and package checks. The maintainer explicitly authorized continuation through whole-package review and delivery.

Reviewed [FEATURE-TASKS.md](FEATURE-TASKS.md) `c95af23df0d1f8471ff5491eadafa9afcd6b07e0`, [FEATURE-TASKS-REVIEW-REPORT.md](FEATURE-TASKS-REVIEW-REPORT.md) `3deedce9e87d3b632931de9ac931abd2859ddd5e`.

### FDOCS-009 · [#76](https://github.com/pchemguy/TrustMarkID/issues/76)

Whole-package review passed. Cross-checked the selector arithmetic, type widths, dependencies, measurement semantics, writer behavior and current-documentation constraint. Prepare the verified main integration and milestone closure before product activation.

Reviewed [FEATURE-QC-REPORT.md](FEATURE-QC-REPORT.md) `9c6bfaf67121900878a87469503cd107ac6358f1`.
