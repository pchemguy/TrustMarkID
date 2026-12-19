# Recovery of UInt36 identifiers

[Protocol](../plan/FEATURE-SPEC.md) | [Wrong IDs](cases.md) | [Case data](wrong.csv) | [Tool instructions](../../../../../tools/recovery/README.md)

**UInt36 produced 29 wrong IDs from 29 source images.** Of 36,298 correct reads, the combined check would discard 1,823 (5.02%). It would leave 2 wrong IDs.

## Recovery by encoding

Model P embedded one ID in each of 10,240 fresh sources at strength 1.5. The PNG and seven JPEGs came from the same marked pixels. Each row counts files. Correct means an exact match of payload, scheme, type and value. Wrong IDs passed validation. The last three columns apply the combined rule after validation. A dash indicates an undefined rate.

| Encoding | Files | No detection | Incompatible | Correct | Wrong ID | Correct lost | % lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 10240 | 2497 | 10 | 7732 | 1 | 64 | 0.83% | 0 |
| JPEG 75 | 10240 | 2582 | 16 | 7641 | 1 | 52 | 0.68% | 0 |
| JPEG 50 | 10240 | 2713 | 21 | 7506 | 0 | 86 | 1.15% | 0 |
| JPEG 30 | 10240 | 3503 | 26 | 6709 | 2 | 378 | 5.63% | 0 |
| JPEG 20 | 10240 | 5706 | 39 | 4488 | 7 | 559 | 12.46% | 1 |
| JPEG 15 | 10240 | 8075 | 59 | 2103 | 3 | 609 | 28.96% | 0 |
| JPEG 10 | 10240 | 10000 | 115 | 119 | 6 | 75 | 63.03% | 0 |
| JPEG 5 | 10240 | 10075 | 156 | 0 | 9 | 0 | - | 1 |
| All files | 81920 | 45151 | 442 | 36298 | 29 | 1823 | 5.02% | 2 |

## Cost of extra checks

The upper-bit rule rejects a raw version field outside 0000 through 0011. The capacity rule rejects a read using every available BCH correction. The combined rule rejects a read meeting either condition. The percentage of wrong IDs kept uses all remaining accepted reads as its denominator.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 29 | 0.0798% |
| Reject upper bits != 00 | 956 | 2.63% | 16 | 55.17% | 13 | 0.0368% |
| Reject exhausted ECC | 1001 | 2.76% | 26 | 89.66% | 3 | 0.0085% |
| Reject either condition | 1823 | 5.02% | 27 | 93.10% | 2 | 0.0058% |

### JPEGs from correctly recovered PNGs

Restricting the cohort to 7,732 correct PNGs before any extra check gives 54,124 JPEG observations. The PNG itself is excluded.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 15 | 0.0527% |
| Reject upper bits != 00 | 924 | 3.25% | 9 | 60.00% | 6 | 0.0218% |
| Reject exhausted ECC | 939 | 3.30% | 14 | 93.33% | 1 | 0.0036% |
| Reject either condition | 1736 | 6.11% | 14 | 93.33% | 1 | 0.0037% |

| Quality | Files | Correct | Wrong IDs | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: |
| JPEG 75 | 7732 | 7612 | 0 | 41 | 0 |
| JPEG 50 | 7732 | 7475 | 0 | 85 | 0 |
| JPEG 30 | 7732 | 6678 | 0 | 376 | 0 |
| JPEG 20 | 7732 | 4466 | 1 | 555 | 0 |
| JPEG 15 | 7732 | 2081 | 1 | 604 | 0 |
| JPEG 10 | 7732 | 119 | 5 | 75 | 0 |
| JPEG 5 | 7732 | 0 | 8 | 0 | 1 |

## Where failures occur

| Embedded scheme or family | Files | Correct | Wrong IDs | Incompatible | No detection | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BCH_SUPER | 81920 | 36298 | 29 | 442 | 45151 | 1823 | 2 |
| rings | 20480 | 12994 | 5 | 50 | 7431 | 702 | 0 |
| shapes | 20480 | 13123 | 4 | 62 | 7291 | 479 | 1 |
| text | 20480 | 9971 | 5 | 103 | 10401 | 546 | 0 |
| texture | 20480 | 210 | 15 | 227 | 20028 | 96 | 1 |

Scheme and family are separate views of the same files. The final two columns apply the combined rule.

Of 29 wrong IDs, 29 changed scheme, 0 kept the scheme but changed type and 0 changed only the value. Across all 36,769 Adobe detections, 471 selected a different scheme from the embedding and 388 disagreed with the recovered protected selector. These conditions can overlap.

### First failing checks

| Rejection reason | Files |
| --- | ---: |
| ECC scheme selector mismatch | 388 |
| incorrect integer width | 18 |
| missing or misaligned text terminator | 24 |
| nonzero partial group | 12 |

## Reproduction and limits

Verified packet replay for all 81,920 files and regenerated all 29 wrong acceptances. All reported distances equal the number of corrections and lie within the selected scheme's limit. A plausible distance alone cannot identify the original codeword.

Raw blocks and audit records are grouped by scheme.

[BCH_SUPER](BCH_SUPER/)

[Outcomes and bit counts](outcomes.csv) | [Policy counts](filters.csv) | [Correction counts and distances](corrections.csv)

Only the prescribed synthetic sources, lengths, character sets, model and JPEG settings are represented. Files sharing a seed are paired. All filters are retrospective. The production reader is unchanged.
