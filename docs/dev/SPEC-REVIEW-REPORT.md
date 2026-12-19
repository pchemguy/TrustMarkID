# TrustMarkID specification review

## Current gate

**Ready.** The protected selector, type code, field rules and seven measured fields agree across the specification, examples and installed output.

## Checks and disposition

- The pinned Adobe Git revision is identifiable in installation metadata. A measured read compares 96 protected positions, keeps the decoder count independent and reports four nullable BCH measurements. Negative detections and unknown schemes have no reference codeword. A known positive with incompatible framing retains its distance. Invalid reference packets give a processing error.
- Each packet contains 96 payload and BCH bits followed by four version bits. The two significant version bits have an exact copy at the start of the protected payload. The next two bits denote ASCII5, unsigned integer, ASCII6 or ASCII7.
- Four schemes and four codes give 14 supported prefixes. Code `01` requires a 36- or 64-bit field. A zero value preserves its type. A frame containing only zeros fails because ASCII5 requires an end bit.
- All 11 selection cases, eight fixed frames, the 61-bit partial group, 68-bit integer boundary, character limits and five worked README payloads match independent checks. The 64 combinations of protected prefix and detected scheme test 48 selector mismatches and two invalid integer widths.
- Negative detections, unknown schemes, inconsistent prefixes and processing errors have distinct handling. Known-scheme measurements survive a mismatch, the identifier stays unavailable and both writers retain their copies. The check cannot guarantee authenticity or repair corruption. No open finding.

## Reviewed inputs

| Document | Git blob |
| --- | --- |
| [PROJECT.md](PROJECT.md) | `a638afe47048a6184da7f2f14c4394017d79930f` |
| [ARCHITECTURE.md](ARCHITECTURE.md) | `f6404191cfc462465f1cf543a800706a17ee51e0` |
| [DECOMPOSITION.md](DECOMPOSITION.md) | `1f07de40b31a912459aa4078ed8736f87c7d7434` |
| [SPEC.md](SPEC.md) | `cf4f7408bcd04ed0dd7476b626e4e715690a3a08` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `b9698e0b454ff2c3770d181787ff9efd3b150f61` |
| [../../README.md](../../README.md) | `e2d2ecbf73c944b4373a0c02d4f87806b788cd12` |
