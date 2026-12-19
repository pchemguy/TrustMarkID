# Experimental design

[Question and scope](FEATURE.md) · [Product architecture](../../../ARCHITECTURE.md)

## Pairing

Use the unmarked study's 10,240 PNG hashes, seeds and four image families. Every source contributes five separate embeddings. The two integer widths impose their own schemes. For the text types, use a balanced random partition within each family. Each family contributes 640 sources per scheme, or 2,560 per text scheme. Reuse each source's assigned scheme across ASCII5, ASCII6 and ASCII7.

Generate a fresh cover for every embedding. Verify its lossless bytes against the control before marking. Encode once, save eight siblings directly from the marked pixels, reopen the bytes and classify independently. Never select attempts for inclusion by their PNG result. The verified-PNG analysis conditions on exact success and is a separate estimate.

## Independence and comparison

Sources are the sampling units. Compare text types within the same seed, quality and scheme. Display integer outcomes with the actual scheme. The two integer widths cannot be compared while holding ECC fixed. Text lengths also vary with scheme. Pooled counts describe the prescribed workload. The same unmarked observation is counted once regardless of how many marked types are compared with it.

## Boundaries and recovery

The experiment driver uses the unchanged generator, codec, model adapter and classifier. The decoder hook records decisions without changing the prediction. The audit compares observed decisions to the original and recovered codewords independently. The reporting path reads verified files and needs no live model. Each block has a deterministic membership, a provenance check, an atomic completion marker and an independent digest. No partial block enters a total.
