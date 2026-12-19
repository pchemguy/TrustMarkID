# Recovery of UInt64 identifiers

[Protocol](../plan/FEATURE-SPEC.md) | [Wrong IDs](cases.md) | [Case data](wrong.csv) | [Tool instructions](../../../../../tools/recovery/README.md)

**UInt64 produced 158 wrong IDs from 153 source images.** Of 31,822 correct reads, the combined check would discard 2,161 (6.79%). It would leave 4 wrong IDs.

## Recovery by encoding

Model P embedded one ID in each of 10,240 fresh sources at strength 1.5. The PNG and seven JPEGs came from the same marked pixels. Each row counts files. Correct means an exact match of payload, scheme, type and value. Wrong IDs passed validation. The last three columns apply the combined rule after validation. A dash indicates an undefined rate.

| Encoding | Files | No detection | Incompatible | Correct | Wrong ID | Correct lost | % lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 10240 | 2558 | 35 | 7644 | 3 | 22 | 0.29% | 0 |
| JPEG 75 | 10240 | 2553 | 54 | 7622 | 11 | 31 | 0.41% | 0 |
| JPEG 50 | 10240 | 2681 | 49 | 7500 | 10 | 198 | 2.64% | 0 |
| JPEG 30 | 10240 | 4360 | 83 | 5778 | 19 | 695 | 12.03% | 1 |
| JPEG 20 | 10240 | 7359 | 108 | 2742 | 31 | 908 | 33.11% | 0 |
| JPEG 15 | 10240 | 9504 | 153 | 530 | 53 | 304 | 57.36% | 3 |
| JPEG 10 | 10240 | 10025 | 186 | 6 | 23 | 3 | 50.00% | 0 |
| JPEG 5 | 10240 | 10028 | 204 | 0 | 8 | 0 | - | 0 |
| All files | 81920 | 49068 | 872 | 31822 | 158 | 2161 | 6.79% | 4 |

## Cost of extra checks

The upper-bit rule rejects a raw version field outside 0000 through 0011. The capacity rule rejects a read using every available BCH correction. The combined rule rejects a read meeting either condition. The percentage of wrong IDs kept uses all remaining accepted reads as its denominator.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 158 | 0.49% |
| Reject upper bits != 00 | 525 | 1.65% | 41 | 25.95% | 117 | 0.37% |
| Reject exhausted ECC | 1775 | 5.58% | 151 | 95.57% | 7 | 0.0233% |
| Reject either condition | 2161 | 6.79% | 154 | 97.47% | 4 | 0.0135% |

### JPEGs from correctly recovered PNGs

Restricting the cohort to 7,644 correct PNGs before any extra check gives 53,508 JPEG observations. The PNG itself is excluded.

| Policy | Correct lost | % correct lost | Wrong caught | % wrong caught | Wrong kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current validation | 0 | 0.00% | 0 | 0.00% | 111 | 0.46% |
| Reject upper bits != 00 | 510 | 2.11% | 21 | 18.92% | 90 | 0.38% |
| Reject exhausted ECC | 1754 | 7.27% | 108 | 97.30% | 3 | 0.0134% |
| Reject either condition | 2126 | 8.82% | 108 | 97.30% | 3 | 0.0136% |

| Quality | Files | Correct | Wrong IDs | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: |
| JPEG 75 | 7644 | 7606 | 0 | 30 | 0 |
| JPEG 50 | 7644 | 7485 | 1 | 198 | 0 |
| JPEG 30 | 7644 | 5758 | 11 | 689 | 1 |
| JPEG 20 | 7644 | 2733 | 24 | 903 | 0 |
| JPEG 15 | 7644 | 527 | 47 | 303 | 2 |
| JPEG 10 | 7644 | 6 | 20 | 3 | 0 |
| JPEG 5 | 7644 | 0 | 8 | 0 | 0 |

## Where failures occur

| Embedded scheme or family | Files | Correct | Wrong IDs | Incompatible | No detection | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BCH_4 | 81920 | 31822 | 158 | 872 | 49068 | 2161 | 4 |
| rings | 20480 | 11338 | 44 | 179 | 8919 | 914 | 2 |
| shapes | 20480 | 11805 | 28 | 136 | 8511 | 662 | 0 |
| text | 20480 | 8662 | 40 | 189 | 11589 | 579 | 1 |
| texture | 20480 | 17 | 46 | 368 | 20049 | 6 | 1 |

Scheme and family are separate views of the same files. The final two columns apply the combined rule.

Of 158 wrong IDs, 22 changed scheme, 22 kept the scheme but changed type and 114 changed only the value. Across all 32,852 Adobe detections, 644 selected a different scheme from the embedding and 724 disagreed with the recovered protected selector. These conditions can overlap.

### First failing checks

| Rejection reason | Files |
| --- | ---: |
| ECC scheme selector mismatch | 724 |
| incorrect integer width | 58 |
| missing or misaligned text terminator | 71 |
| nonzero partial group | 19 |

## Reproduction and limits

Verified packet replay for all 81,920 files and regenerated all 158 wrong acceptances. All reported distances equal the number of corrections and lie within the selected scheme's limit. A plausible distance alone cannot identify the original codeword.

Raw blocks and audit records are grouped by scheme.

[BCH_4](BCH_4/)

[Outcomes and bit counts](outcomes.csv) | [Policy counts](filters.csv) | [Correction counts and distances](corrections.csv)

Only the prescribed synthetic sources, lengths, character sets, model and JPEG settings are represented. Files sharing a seed are paired. All filters are retrospective. The production reader is unchanged.
