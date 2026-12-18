# TrustMarkID handoff

## Milestone 7.1 — Protected prefix

The codec and full prefix matrix pass 157 focused cases and 358 offline tests. Adobe corrected all 384 individual protected-bit errors in the independent packet check. [Review](features/003_3db9529-sstt/7.1.md). Proceed to T-057 after milestone closure.

## Scope and control

Campaign `003_3db9529` covers the protected `sstt` prefix, shared unsigned type and exact selector validation. The maintainer delegates decisions from feature brief through verified publication of v0.7.0. The scope is strict and has no other pending work.

Preparation uses `design-docs/003_3db9529-sstt` from [main](https://github.com/pchemguy/TrustMarkID/commit/3db9529a584e12ca124c9bd6f1733831a94a9c61). Implementation uses `feature/003_3db9529-sstt` from [the preparation merge](https://github.com/pchemguy/TrustMarkID/commit/9e5c9f453de7a65bfd1bb0e8edabe616dfa97dbf). Both target `main`. [Decision record](FEATURE_PREPARATION.md) and [preparation tasks](FEATURE_DOCS_TASKS.md) with [implementation tasks](FEATURE-TASKS.md) identify the owners. Check the live heads, tracking and [publication](https://github.com/pchemguy/TrustMarkID/releases/tag/v0.7.0) when resuming. A matching published release completes this scope.
