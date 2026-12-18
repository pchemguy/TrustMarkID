# TrustMarkID specification review

## Current gate

**Ready.** The protected selector, type code, field rules and inspection outcomes agree across the product documentation.

## Checks and disposition

- Each packet contains 96 payload and BCH bits followed by four version bits. The two significant version bits have an exact copy at the start of the protected payload. The next two bits denote ASCII5, unsigned integer, ASCII6 or ASCII7.
- Four schemes and four codes give 14 supported prefixes. Code `01` requires a 36- or 64-bit field. A zero value preserves its type. A frame containing only zeros fails because ASCII5 requires an end bit.
- All 11 selection cases, eight fixed frames, the 61-bit partial group, 68-bit integer boundary, character limits and five worked README payloads match independent checks. The 64 combinations of protected prefix and detected scheme test 48 selector mismatches and two invalid integer widths.
- Negative detections, unknown schemes, inconsistent prefixes and processing errors have distinct handling. Known-scheme measurements survive a mismatch, the identifier stays unavailable and both writers retain their copies. The check cannot guarantee authenticity or repair corruption. No open finding.

## Reviewed inputs

| Document | Git blob |
| --- | --- |
| [PROJECT.md](PROJECT.md) | `d30d46d9068b058796f37cad587126c3bad64e6d` |
| [ARCHITECTURE.md](ARCHITECTURE.md) | `05140267e360a796bab64b1396bd88b084b0f5c5` |
| [DECOMPOSITION.md](DECOMPOSITION.md) | `bbe004b2581dacf9b8ef7c6320985e59c9a1905a` |
| [SPEC.md](SPEC.md) | `90652c1b2df0bfb7d2a5caf4f39cb9487bc0af28` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `b9698e0b454ff2c3770d181787ff9efd3b150f61` |
| [../../README.md](../../README.md) | `b2ecd9cf3fc368deabe459fb5e9c203b6f51597f` |
