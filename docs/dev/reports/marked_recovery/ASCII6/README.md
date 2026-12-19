# Recovery of ASCII6 identifiers

[Protocol](../plan/FEATURE-SPEC.md) | [Wrong IDs](cases.md) | [Case data](wrong.csv) | [Tool instructions](../../../../../tools/recovery/README.md)

**ASCII6 produced 159 wrong IDs from 155 source images.** Of 32,961 correct reads, the combined check would discard 2,188 (6.64%). It would leave 5 wrong IDs.

## Recovery by encoding

Model P embedded one ID in each of 10,240 fresh sources at strength 1.5. The PNG and seven JPEGs came from the same marked pixels. Each row counts files. Correct means an exact match of payload, scheme, type and value. Wrong IDs passed validation. The last three columns apply the combined rule after validation. A dash indicates an undefined rate.

| Encoding | Files | No detection | Incompatible | Correct | Wrong ID | Correct lost | % lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 10240 | 2499 | 60 | 7675 | 6 | 51 | 0.66% | 0 |
| JPEG 75 | 10240 | 2542 | 53 | 7637 | 8 | 64 | 0.84% | 0 |
| JPEG 50 | 10240 | 2698 | 45 | 7492 | 5 | 188 | 2.51% | 0 |
| JPEG 30 | 10240 | 4147 | 87 | 5987 | 19 | 700 | 11.69% | 1 |
| JPEG 20 | 10240 | 6892 | 147 | 3163 | 38 | 766 | 24.22% | 2 |
| JPEG 15 | 10240 | 9058 | 168 | 975 | 39 | 408 | 41.85% | 2 |
| JPEG 10 | 10240 | 9976 | 202 | 32 | 30 | 11 | 34.38% | 0 |
| JPEG 5 | 10240 | 10042 | 184 | 0 | 14 | 0 | - | 0 |
| All files | 81920 | 47854 | 946 | 32961 | 159 | 2188 | 6.64% | 5 |

## Cost of extra checks

The upper-bit rule rejects a raw version field outside 0000 through 0011. The capacity rule rejects a read using every available BCH correction. The combined rule rejects a read meeting either condition. The percentage of wrong IDs kept uses all remaining accepted reads as its denominator.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 159 | 0.48% |
| Reject upper bits != 00 | 686 | 2.08% | 43 | 27.04% | 116 | 0.36% |
| Reject exhausted ECC | 1648 | 5.00% | 153 | 96.23% | 6 | 0.0192% |
| Reject either condition | 2188 | 6.64% | 154 | 96.86% | 5 | 0.0162% |

### JPEGs from correctly recovered PNGs

Restricting the cohort to 7,675 correct PNGs before any extra check gives 53,725 JPEG observations. The PNG itself is excluded.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 123 | 0.49% |
| Reject upper bits != 00 | 654 | 2.60% | 28 | 22.76% | 95 | 0.39% |
| Reject exhausted ECC | 1601 | 6.35% | 117 | 95.12% | 6 | 0.0254% |
| Reject either condition | 2115 | 8.39% | 118 | 95.93% | 5 | 0.0217% |

| Quality | Files | Correct | Wrong IDs | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: |
| JPEG 75 | 7675 | 7612 | 1 | 54 | 0 |
| JPEG 50 | 7675 | 7474 | 1 | 184 | 0 |
| JPEG 30 | 7675 | 5966 | 17 | 699 | 1 |
| JPEG 20 | 7675 | 3147 | 32 | 762 | 2 |
| JPEG 15 | 7675 | 966 | 35 | 405 | 2 |
| JPEG 10 | 7675 | 32 | 26 | 11 | 0 |
| JPEG 5 | 7675 | 0 | 11 | 0 | 0 |

## Where failures occur

| Embedded scheme or family | Files | Correct | Wrong IDs | Incompatible | No detection | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BCH_SUPER | 20480 | 9063 | 6 | 103 | 11308 | 494 | 0 |
| BCH_5 | 20480 | 8239 | 11 | 185 | 12045 | 528 | 0 |
| BCH_4 | 20480 | 8034 | 32 | 222 | 12192 | 514 | 1 |
| BCH_3 | 20480 | 7625 | 110 | 436 | 12309 | 652 | 4 |
| rings | 20480 | 11787 | 44 | 181 | 8468 | 917 | 2 |
| shapes | 20480 | 12120 | 33 | 167 | 8160 | 626 | 2 |
| text | 20480 | 8987 | 46 | 206 | 11241 | 604 | 1 |
| texture | 20480 | 67 | 36 | 392 | 19985 | 41 | 0 |

Scheme and family are separate views of the same files. The final two columns apply the combined rule.

Of 159 wrong IDs, 25 changed scheme, 34 kept the scheme but changed type and 100 changed only the value. Across all 34,066 Adobe detections, 491 selected a different scheme from the embedding and 669 disagreed with the recovered protected selector. These conditions can overlap.

### First failing checks

| Rejection reason | Files |
| --- | ---: |
| ECC scheme selector mismatch | 669 |
| incorrect integer width | 30 |
| missing or misaligned text terminator | 82 |
| nonzero partial group | 165 |

## Reproduction and limits

Verified packet replay for all 81,920 files and regenerated all 159 wrong acceptances. All reported distances equal the number of corrections and lie within the selected scheme's limit. A plausible distance alone cannot identify the original codeword.

Raw blocks and audit records are grouped by scheme.

[BCH_SUPER](BCH_SUPER/) | [BCH_5](BCH_5/) | [BCH_4](BCH_4/) | [BCH_3](BCH_3/)

[Outcomes and bit counts](outcomes.csv) | [Policy counts](filters.csv) | [Correction counts and distances](corrections.csv)

Only the prescribed synthetic sources, lengths, character sets, model and JPEG settings are represented. Files sharing a seed are paired. All filters are retrospective. The production reader is unchanged.
