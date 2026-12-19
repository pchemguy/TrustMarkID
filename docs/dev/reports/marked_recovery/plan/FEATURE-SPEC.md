# Recovery measurement protocol

[Question](FEATURE.md) · [Pairing](FEATURE_ARCHITECTURE.md) · [Responsibilities](FEATURE_DECOMPOSITION.md) · [Payload format](../../../spec/PAYLOAD.md)

## R1 · Source and assignment

Use seeds 25,000,000 through 25,010,239, generator index equal to seed minus 25,000,000. Match the family and PNG SHA-256 to [the controls](../../synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/observations/png.csv). Within each family, sort seeds by the SHA-256 of ASCII `recovery:<seed>`, breaking ties numerically. Assign consecutive quarters to the four schemes in the order below. Apply this mapping only to text, identically for all three text types.

| Scheme | Capacity | Integer | ASCII5 length | ASCII6 length | ASCII7 length |
| --- | ---: | --- | ---: | ---: | ---: |
| BCH_SUPER | 8 | UInt36 | 7 | 6 | 5 |
| BCH_5 | 5 | — | 11 | 9 | 8 |
| BCH_4 | 4 | UInt64 | 12 | 10 | 9 |
| BCH_3 | 3 | — | 14 | 11 | 10 |

Generate deterministic unique IDs within each type in seed order. Use a separate Python random stream per seed and type, initialized with `recovery:<type>:<seed>`. Redraw collisions. UInt36 spans 0 through 2^36 − 1 and UInt64 spans 2^36 through 2^64 − 1. Use uppercase letters for ASCII5, a digit and uppercase letters for ASCII6, and lowercase x followed by mixed-case letters and digits for ASCII7. Use the maximum fitting length for the assigned scheme. Plan case-sensitively with the production codec. Fail if type, value or strongest fitting scheme differs from the assignment. This samples fixed lengths and restricted alphabets, not every legal identifier.

## R2 · Image series

Pin Adobe [4c60b9fdb4](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac). Record the installed revision before each experiment. Capture model, generator, font, software versions and settings. Use model P on CPU with binary ECC and strength 1.5. Use one inference thread per worker. Use a fresh 512 × 512 RGB source for each type. Embed exactly once per primary observation group. Save PNG at compression level 1 and JPEG at qualities 75, 50, 30, 20, 15, 10 and 5 with 4:2:0 chroma subsampling. Each file derives directly from the same marked pixels. Reopen every file before reading. Do not retry a failed detection as a new observation.

## R3 · Outcomes and truth

One record per seed, type and encoding. Save the family, scheme and identifier at embedding, format, file digest, 100 raw decisions, observed payload and scheme on detection, type and identifier on acceptance, first parser error on rejection and measured statistics. Serialize IDs as JSON strings. Use zero-based bit positions.

| Outcome | Requirement |
| --- | --- |
| No detection | Adobe reports no binary payload. Leave all recovered fields and correction metrics empty. |
| Incompatible | Adobe detects a payload and the TrustMarkID parser rejects it. Retain first failure and measured BCH data. |
| Correct | Scheme, protected payload, type and value all match the embedding. |
| Wrong ID | TrustMarkID accepts a result with a different value or type. Flag any framing disagreement with an identical typed ID for review before counting. |

Compare positions 0–95 to the **original** encoded payload and ECC for the actual protected error count, even on undetected reads. On detection, separately compare to the **recovered** codeword under the selected scheme for re-encoding distance. Capture reported corrections, capacity and their ratio. Retain the mean and tenth percentile of absolute decoder scores and the smaller absolute selector score. The raw bits at 96–97 are the upper field. Compare bits 98–99 with the embedded selector on every read and with the recovered protected selector on every detection. Classify wrong acceptances by changed scheme, unchanged scheme with changed type, or unchanged scheme and type.

## R4 · Replay, controls and denominators

Evaluate four policies on the same accepted records. Keep everything, reject nonzero upper bits, reject full correction utilization, or reject either condition. No re-decoding or change to the CLI. Count discarded correct reads divided by all correct reads, removed wrong IDs divided by all wrong IDs and remaining wrong IDs divided by retained acceptances. Leave rates undefined for zero denominators. Report the unconditional outcomes by encoding and the JPEG subset whose PNG recovered correctly before filters. Keep all-attempt rates separate from conditional rates. Record each wrong ID that survives, including any with a matching scheme, type and unused capacity.

Group by type, embedded scheme, encoding and image family. Analyze the paired text comparisons by shared seed. Count distinct sources separately. Compare unmarked detections and false acceptances with the same filters using report 07 once. Report measured rates only for these data. The control sample informed the filters and is not an independent validation sample.

## R5 · Checkpoints and exclusions

Each of 14 cells has ten ordered blocks of equal size. A block contains 1,024 integer or 256 text embeddings and all eight reads each. Use a fixed schedule, provenance checks, atomic file replacement and hashes. Resume only verified blocks with matching inputs. A worker failure leaves its incomplete output ineligible. Stop on drift, duplicate keys, invalid scores, inconsistent metrics, replay errors or missing outcomes. Regenerate every wrong case for verification and keep repeat measurements outside the sample. Release no model files, image files, tokens or transient output. All stages use the same pinned revision.
