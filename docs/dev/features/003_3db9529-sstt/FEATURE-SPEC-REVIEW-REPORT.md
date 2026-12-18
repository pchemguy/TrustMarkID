# Protected selector specification review

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-7--protected-scheme-selector) alone controls product tasks.

## Current gate

**Ready.** The two protected fields fit four bits. The data type and scheme determine one field grammar for each legal pair.

## Checks and disposition

Four schemes times four type codes yield 16 combinations. Twelve text and two integer combinations are valid. The 61- and 75-bit schemes cannot carry the unsigned code. A four-bit all-zero prefix can start a valid ASCII5 frame, but a zero-filled payload has no terminator. Each selector has three unequal alternatives. The contract covers negative detection, unknown schemes, measured results and saved copies. No open finding.

## Reviewed inputs

| Document | Git blob |
| --- | --- |
| [FEATURE.md](FEATURE.md) | `086177330052c31ead144290f60ce511dae076b4` |
| [FEATURE_ARCHITECTURE.md](FEATURE_ARCHITECTURE.md) | `2b9f1795a8b851c31bd425dad5dbd5b5c65dd8f9` |
| [FEATURE_DECOMPOSITION.md](FEATURE_DECOMPOSITION.md) | `3add7b39ea6279324ec224495df9ded8eac99fad` |
| [FEATURE-SPEC.md](FEATURE-SPEC.md) | `81eec845ebce54226db4a058a6f09b735a25e66f` |
| [spec/PAYLOAD.md](../../spec/PAYLOAD.md) | `b105054760f7078aed53bfb9435320747fb8ba16` |
| [SPEC.md](../../SPEC.md) | `e501baa9a52e6ff86bf477eb3e114b315582caac` |
