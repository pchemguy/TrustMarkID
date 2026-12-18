# Protected scheme selector

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-7--protected-scheme-selector) alone controls product tasks.

Each TrustMarkID identifier begins with four protected bits, `sstt`. The first two copy the two unprotected TrustMark version bits that select the BCH scheme. The second pair identifies ASCII5, unsigned integer, ASCII6 or ASCII7, in binary order. The scheme fixes the integer width. The [payload rules](../../spec/PAYLOAD.md) govern text normalization, end bits and padding.

A reader compares both selector bits with the scheme reported by Adobe. On a mismatch it classifies a detected watermark as `incompatible` and withholds the ID. The same check governs ordinary and measured reads and inspection of saved copies. No reader attempts another interpretation or retries another scheme. A match cannot guarantee correct recovery or authenticity.

Model P operates in binary mode with ECC. The strongest fitting scheme determines capacity. The [CLI](../../SPEC.md#invocation), strength, supported image formats and six measurements follow the command contract.
