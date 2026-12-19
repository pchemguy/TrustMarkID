# Measurement and verification

[Design](FEATURE_ARCHITECTURE.md) · [CLI components](../../../DECOMPOSITION.md)

| Component | Inputs and responsibility | Checkpoint |
| --- | --- | --- |
| Assignment | Match seed, family and PNG hash to one control. Choose a deterministic typed ID and verify the encoding plan. | Reproduce the same schedule in every worker and the audit. |
| Embedding | Regenerate RGB pixels, compare the PNG digest, embed with the planned scheme, form eight independent files and reopen them. | One row per seed, type and encoding. Preserve failure rows. |
| Inspection | Capture 100 decisions, the model statistics and the actual classifier output. | Separate undetected, incompatible, correct and wrong-ID cases. Preserve recovered payloads. |
| Audit | Rebuild original protected codewords. Replay every decision with Adobe and the TrustMarkID parser. Re-encode detected payloads, check metrics, verify any wrong ID against its exact expected value. | Approve complete blocks only. Regenerate wrong cases for a second image read. |
| Report | Reduce immutable audited records by type, scheme, encoding and family. Check coverage, rule counts and paired comparisons independently. | Publish one type report per phase and one cross-type analysis. |

## Evidence boundaries

Every observation carries the embedded and observed identity, raw bits and encoded file hash. A missing detection carries empty recovered fields. A rejection has an error reason and no validated ID. IDs use JSON strings to retain arbitrary ASCII. The audit uses the pinned Adobe binary codec as an independent check on framing and distance. The protected payload includes the four-bit prefix. Bits 96 through 99 remain separate.

The command-line reader, model weights, codec, source generator, control records and product documents are read-only inputs. The experiment owns its runner, tests, evidence and reports. Each run verifies its dependency record before reading images.
