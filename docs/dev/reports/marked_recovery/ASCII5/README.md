# Recovery of ASCII5 identifiers

[Protocol](../plan/FEATURE-SPEC.md) | [Wrong IDs](cases.md) | [Case data](wrong.csv) | [Tool instructions](../../../../../tools/recovery/README.md)

**ASCII5 produced 256 wrong IDs from 248 source images.** Of 32,960 correct reads, the combined check would discard 2,181 (6.62%). It would leave 4 wrong IDs.

## Recovery by encoding

Model P embedded one ID in each of 10,240 fresh sources at strength 1.5. The PNG and seven JPEGs came from the same marked pixels. Each row counts files. Correct means an exact match of payload, scheme, type and value. Wrong IDs passed validation. The last three columns apply the combined rule after validation. A dash indicates an undefined rate.

| Encoding | Files | No detection | Incompatible | Correct | Wrong ID | Correct lost | % lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 10240 | 2478 | 59 | 7689 | 14 | 49 | 0.64% | 1 |
| JPEG 75 | 10240 | 2530 | 44 | 7650 | 16 | 64 | 0.84% | 0 |
| JPEG 50 | 10240 | 2687 | 53 | 7480 | 20 | 211 | 2.82% | 1 |
| JPEG 30 | 10240 | 4100 | 75 | 6025 | 40 | 674 | 11.19% | 0 |
| JPEG 20 | 10240 | 6915 | 130 | 3134 | 61 | 790 | 25.21% | 1 |
| JPEG 15 | 10240 | 9030 | 193 | 953 | 64 | 372 | 39.03% | 1 |
| JPEG 10 | 10240 | 9986 | 194 | 29 | 31 | 21 | 72.41% | 0 |
| JPEG 5 | 10240 | 10034 | 196 | 0 | 10 | 0 | - | 0 |
| All files | 81920 | 47760 | 944 | 32960 | 256 | 2181 | 6.62% | 4 |

## Cost of extra checks

The upper-bit rule rejects a raw version field outside 0000 through 0011. The capacity rule rejects a read using every available BCH correction. The combined rule rejects a read meeting either condition. The percentage of wrong IDs kept uses all remaining accepted reads as its denominator.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 256 | 0.77% |
| Reject upper bits != 00 | 712 | 2.16% | 85 | 33.20% | 171 | 0.53% |
| Reject exhausted ECC | 1618 | 4.91% | 246 | 96.09% | 10 | 0.0319% |
| Reject either condition | 2181 | 6.62% | 252 | 98.44% | 4 | 0.0130% |

### JPEGs from correctly recovered PNGs

Restricting the cohort to 7,689 correct PNGs before any extra check gives 53,823 JPEG observations. The PNG itself is excluded.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 175 | 0.69% |
| Reject upper bits != 00 | 686 | 2.72% | 50 | 28.57% | 125 | 0.51% |
| Reject exhausted ECC | 1579 | 6.27% | 170 | 97.14% | 5 | 0.0212% |
| Reject either condition | 2118 | 8.40% | 173 | 98.86% | 2 | 0.0087% |

| Quality | Files | Correct | Wrong IDs | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: |
| JPEG 75 | 7689 | 7625 | 0 | 57 | 0 |
| JPEG 50 | 7689 | 7467 | 2 | 210 | 0 |
| JPEG 30 | 7689 | 6009 | 29 | 672 | 0 |
| JPEG 20 | 7689 | 3123 | 55 | 788 | 1 |
| JPEG 15 | 7689 | 949 | 54 | 370 | 1 |
| JPEG 10 | 7689 | 29 | 26 | 21 | 0 |
| JPEG 5 | 7689 | 0 | 9 | 0 | 0 |

## Where failures occur

| Embedded scheme or family | Files | Correct | Wrong IDs | Incompatible | No detection | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BCH_SUPER | 20480 | 9134 | 4 | 116 | 11226 | 492 | 0 |
| BCH_5 | 20480 | 8316 | 15 | 202 | 11947 | 518 | 0 |
| BCH_4 | 20480 | 7955 | 37 | 221 | 12267 | 539 | 0 |
| BCH_3 | 20480 | 7555 | 200 | 405 | 12320 | 632 | 4 |
| rings | 20480 | 11811 | 59 | 168 | 8442 | 929 | 1 |
| shapes | 20480 | 12138 | 53 | 157 | 8132 | 615 | 0 |
| text | 20480 | 8942 | 63 | 215 | 11260 | 604 | 1 |
| texture | 20480 | 69 | 81 | 404 | 19926 | 33 | 2 |

Scheme and family are separate views of the same files. The final two columns apply the combined rule.

Of 256 wrong IDs, 30 changed scheme, 21 kept the scheme but changed type and 205 changed only the value. Across all 34,160 Adobe detections, 541 selected a different scheme from the embedding and 728 disagreed with the recovered protected selector. These conditions can overlap.

### First failing checks

| Rejection reason | Files |
| --- | ---: |
| ECC scheme selector mismatch | 728 |
| incorrect integer width | 55 |
| missing or misaligned text terminator | 90 |
| nonzero partial group | 71 |

## Reproduction and limits

Verified packet replay for all 81,920 files and regenerated all 256 wrong acceptances. All reported distances equal the number of corrections and lie within the selected scheme's limit. A plausible distance alone cannot identify the original codeword.

Raw blocks and audit records are grouped by scheme.

[BCH_SUPER](BCH_SUPER/) | [BCH_5](BCH_5/) | [BCH_4](BCH_4/) | [BCH_3](BCH_3/)

[Outcomes and bit counts](outcomes.csv) | [Policy counts](filters.csv) | [Correction counts and distances](corrections.csv)

Only the prescribed synthetic sources, lengths, character sets, model and JPEG settings are represented. Files sharing a seed are paired. All filters are retrospective. The production reader is unchanged.
