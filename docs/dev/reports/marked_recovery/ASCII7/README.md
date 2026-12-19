# Recovery of ASCII7 identifiers

[Protocol](../plan/FEATURE-SPEC.md) | [Wrong IDs](cases.md) | [Case data](wrong.csv) | [Tool instructions](../../../../../tools/recovery/README.md)

**ASCII7 produced 238 wrong IDs from 233 source images.** Of 32,777 correct reads, the combined check would discard 2,146 (6.55%). It would leave 4 wrong IDs.

## Recovery by encoding

Model P embedded one ID in each of 10,240 fresh sources at strength 1.5. The PNG and seven JPEGs came from the same marked pixels. Each row counts files. Correct means an exact match of payload, scheme, type and value. Wrong IDs passed validation. The last three columns apply the combined rule after validation. A dash indicates an undefined rate.

| Encoding | Files | No detection | Incompatible | Correct | Wrong ID | Correct lost | % lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 10240 | 2523 | 38 | 7659 | 20 | 57 | 0.74% | 2 |
| JPEG 75 | 10240 | 2561 | 43 | 7617 | 19 | 64 | 0.84% | 0 |
| JPEG 50 | 10240 | 2723 | 56 | 7453 | 8 | 236 | 3.17% | 0 |
| JPEG 30 | 10240 | 4172 | 75 | 5969 | 24 | 618 | 10.35% | 0 |
| JPEG 20 | 10240 | 6946 | 114 | 3114 | 66 | 803 | 25.79% | 1 |
| JPEG 15 | 10240 | 9104 | 159 | 920 | 57 | 346 | 37.61% | 0 |
| JPEG 10 | 10240 | 9982 | 185 | 45 | 28 | 22 | 48.89% | 1 |
| JPEG 5 | 10240 | 10046 | 178 | 0 | 16 | 0 | - | 0 |
| All files | 81920 | 48057 | 848 | 32777 | 238 | 2146 | 6.55% | 4 |

## Cost of extra checks

The upper-bit rule rejects a raw version field outside 0000 through 0011. The capacity rule rejects a read using every available BCH correction. The combined rule rejects a read meeting either condition. The percentage of wrong IDs kept uses all remaining accepted reads as its denominator.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 238 | 0.72% |
| Reject upper bits != 00 | 654 | 2.00% | 85 | 35.71% | 153 | 0.47% |
| Reject exhausted ECC | 1607 | 4.90% | 230 | 96.64% | 8 | 0.0257% |
| Reject either condition | 2146 | 6.55% | 234 | 98.32% | 4 | 0.0131% |

### JPEGs from correctly recovered PNGs

Restricting the cohort to 7,659 correct PNGs before any extra check gives 53,613 JPEG observations. The PNG itself is excluded.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 176 | 0.70% |
| Reject upper bits != 00 | 621 | 2.48% | 58 | 32.95% | 118 | 0.48% |
| Reject exhausted ECC | 1563 | 6.25% | 172 | 97.73% | 4 | 0.0170% |
| Reject either condition | 2073 | 8.28% | 174 | 98.86% | 2 | 0.0087% |

| Quality | Files | Correct | Wrong IDs | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: |
| JPEG 75 | 7659 | 7594 | 0 | 59 | 0 |
| JPEG 50 | 7659 | 7432 | 1 | 233 | 0 |
| JPEG 30 | 7659 | 5950 | 18 | 618 | 0 |
| JPEG 20 | 7659 | 3094 | 62 | 797 | 1 |
| JPEG 15 | 7659 | 911 | 55 | 344 | 0 |
| JPEG 10 | 7659 | 45 | 26 | 22 | 1 |
| JPEG 5 | 7659 | 0 | 14 | 0 | 0 |

## Where failures occur

| Embedded scheme or family | Files | Correct | Wrong IDs | Incompatible | No detection | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BCH_SUPER | 20480 | 9028 | 7 | 111 | 11334 | 478 | 0 |
| BCH_5 | 20480 | 8313 | 13 | 159 | 11995 | 480 | 0 |
| BCH_4 | 20480 | 7856 | 43 | 206 | 12375 | 559 | 1 |
| BCH_3 | 20480 | 7580 | 175 | 372 | 12353 | 629 | 3 |
| rings | 20480 | 11695 | 60 | 157 | 8568 | 891 | 1 |
| shapes | 20480 | 12101 | 50 | 132 | 8197 | 609 | 1 |
| text | 20480 | 8917 | 66 | 189 | 11308 | 616 | 0 |
| texture | 20480 | 64 | 62 | 370 | 19984 | 30 | 2 |

Scheme and family are separate views of the same files. The final two columns apply the combined rule.

Of 238 wrong IDs, 30 changed scheme, 19 kept the scheme but changed type and 189 changed only the value. Across all 33,863 Adobe detections, 491 selected a different scheme from the embedding and 650 disagreed with the recovered protected selector. These conditions can overlap.

### First failing checks

| Rejection reason | Files |
| --- | ---: |
| ECC scheme selector mismatch | 650 |
| incorrect integer width | 55 |
| missing or misaligned text terminator | 60 |
| nonzero partial group | 83 |

## Reproduction and limits

Verified packet replay for all 81,920 files and regenerated all 238 wrong acceptances. All reported distances equal the number of corrections and lie within the selected scheme's limit. A plausible distance alone cannot identify the original codeword.

Raw blocks and audit records are grouped by scheme.

[BCH_SUPER](BCH_SUPER/) | [BCH_5](BCH_5/) | [BCH_4](BCH_4/) | [BCH_3](BCH_3/)

[Outcomes and bit counts](outcomes.csv) | [Policy counts](filters.csv) | [Correction counts and distances](corrections.csv)

Only the prescribed synthetic sources, lengths, character sets, model and JPEG settings are represented. Files sharing a seed are paired. All filters are retrospective. The production reader is unchanged.
