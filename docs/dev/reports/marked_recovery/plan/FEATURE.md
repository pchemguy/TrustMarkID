# Can a valid ID be trusted after JPEG compression?

Measure how often TrustMarkID returns the embedded ID, returns a different valid ID, rejects the detection, or finds no mark. Determine how much genuine recovery two proposed checks would sacrifice for the wrong IDs they catch. One check requires the upper two version bits to be zero. The other requires unused BCH correction capacity.

## Population and questions

Use the 10,240 sources of [the unmarked experiment](../../synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/README.md). Embed all five identifier types separately in fresh source pixels using model P, binary ECC and strength 1.5. For each type, inspect the lossless result and seven JPEGs. This yields 51,200 embeddings and 409,600 file reads. Cover all 14 supported type and scheme combinations. Keep the ECC assignment per source identical across text types.

- Which readings pass validation with the wrong ID? Can both checks miss a wrong ID even when the marked PNG read back correctly?
- How do JPEG quality, data type, ECC scheme and image family affect recovery and the cost of each rule?
- How do the checks behave on the same sources without an embedding?

Publish the five type reports and one combined analysis with case records, reproducible inputs and restart points. Report every attempt, including failed PNGs. Separate outcomes per file and per source. Use known embedded payloads as ground truth.

## Boundaries

Use the current CLI behavior. Evaluate filters offline. Exclude removal, overwriting, cascaded JPEGs, production thresholds and generalizations to real photographs. No changes to product behavior, development documents, version or distribution. Keep generated images and model weights outside Git.
