# TrustMarkID specification review

## Current gate

**Ready.** The command and payload contracts agree on scheme selection, detected parity, typed results, statistics and saved-copy outcomes.

## Checks and disposition

- The packet has 96 payload and BCH bits plus four unprotected version bits. The last two select the scheme. Their XOR yields `0`, `1`, `1` and `0` for selectors `00` through `11`. Each four-bit prefix includes parity and one of five three-bit type codes. The remaining three codes are reserved.
- The documented capacities account for the prefix and text end bits. All 11 selection examples, eight fixed 40-bit frames, the 61-bit partial group, 68-bit integer boundary and five complete README examples agree with the codec. The negative vectors cover parity, field width and nonzero partial padding.
- A negative flag prevents frame inspection. A detected mismatch means `incompatible`. Known-scheme measurements survive, identifier fields do not supply a value, and both writers preserve the copy on failed verification. A processing error has a separate diagnostic.
- The limits distinguish a parity disagreement from recovery and authentication. The contract requires no inferred scheme or repair. No open finding.

## Reviewed inputs

| Document | Git blob |
| --- | --- |
| [PROJECT.md](PROJECT.md) | `809d0cc45e2e23183e92e1097e062eb10f0dc1c7` |
| [ARCHITECTURE.md](ARCHITECTURE.md) | `c8cfa8ad059590bf834063df33aa4d6cbb41c690` |
| [DECOMPOSITION.md](DECOMPOSITION.md) | `44c488200af5d33437a507dccc84d451ef1f3176` |
| [SPEC.md](SPEC.md) | `e501baa9a52e6ff86bf477eb3e114b315582caac` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `b105054760f7078aed53bfb9435320747fb8ba16` |
| [../../README.md](../../README.md) | `2fa79f3f7c079b63d19c35622875bb4ca2988a57` |
