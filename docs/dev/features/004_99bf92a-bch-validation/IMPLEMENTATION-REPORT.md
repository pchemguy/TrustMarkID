# BCH validation implementation

The [Phase 8 review](PHASE-REPORT.md) passes for v0.8.0. The package uses the corrected Adobe decoder, records the installed revision for experiments and reports a separate 96-bit re-encoding distance for `check --stats` and `read --stats`. Ordinary operations use the same dependency without the statistics hook. The `sstt` format and scheme selection are unchanged.

| Work | Verification | Published task commits |
| --- | --- | --- |
| Git installation and recording | [8.1](8.1.md) | [T-060](https://github.com/pchemguy/TrustMarkID/commit/259b4b0887e63e508bae643059257bc102d09f34), [T-061](https://github.com/pchemguy/TrustMarkID/commit/0925981249a8ab6eb4f80e998131729bf193cd11) |
| Packet distance and installed results | [8.2](8.2.md) | [T-062](https://github.com/pchemguy/TrustMarkID/commit/2de86402ecd9c047c5cbe2009b6c492e4287a8d6), [T-063](https://github.com/pchemguy/TrustMarkID/commit/76dc5144200d291dc48ce53c06c5bfeec29a0718) |
| Product incorporation and release readiness | [T-064](https://github.com/pchemguy/TrustMarkID/issues/109) | [Main task ownership](../../TASKS.md#phase-8--bch-validation) |

[The preparation merge](https://github.com/pchemguy/TrustMarkID/commit/7d34853b451e2dcd74943fdf6a46aed680e4ecc0) anchors the feature branch. [The archive index](README.md) maps decisions to the product documents. The release procedure requires verified default-branch integration, an exact release commit, matching tag, public notes and no uploaded assets. Check [v0.8.0](https://github.com/pchemguy/TrustMarkID/releases/tag/v0.8.0) for publication.

## Interpretation

Distance measures agreement with a regenerated packet. It cannot determine how many bits changed since embedding without the original codeword. In the independent [unmarked controls](../../reports/synthetic_false_positives/2026-12-19-03-bch-validation/README.md), 31 compatible IDs remained after the decoder checks. No confidence threshold or authentication claim is supported.
