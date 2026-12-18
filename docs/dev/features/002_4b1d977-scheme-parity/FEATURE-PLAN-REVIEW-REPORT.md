# Delivery strategy and layout review

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-6--ecc-scheme-parity) alone controls product tasks.

**Ready.** The two delivery milestones isolate exact bit behavior from installed command coverage. The separate phase review checks combined behavior, documentation and release readiness. The package layout allocates the codec, paired tests, fixture directory, CLI, operation tests and live model checks. No new dependency, directory or entry point is needed.

## Reviewed inputs

[FEATURE-PLAN](FEATURE-PLAN.md) `8f0c4f39c552220c7d33a6bf382b6edd298dd51f`, [FEATURE-SPEC](FEATURE-SPEC.md) `3800f65468d843898541a462efeb5a88adcc9151`, [FEATURE_DECOMPOSITION](FEATURE_DECOMPOSITION.md) `2b3f88c6a44fde48a0ed30451ded76f44e3fade2`, [PLAN](../../PLAN.md) `ae239f4a9cc93abab387f4095d25b57da5429091`, [layout](../../layout.md) `333c280fe7986ec64b446c92f6f19858212a6dc0`.

## Disposition

Use tmid/src/tmid/codec.py for the prefix and tmid/tests for verification. The fixture manifest owns the expected reading of saved images. README and the payload reference cover the labels, capacity and examples. Source release evidence uses the existing tools directory. No blocker.
