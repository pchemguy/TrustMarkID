# When does TrustMarkID accept a wrong identifier?

[Interactive report](TrustMarkID-recovery.html) · [19 cases that passed both checks](tables/survivors.csv) · [All 840 wrong IDs](tables/wrong.csv) · [Protocol](plan/FEATURE-SPEC.md) · [Reproduction](../../../../tools/recovery/README.md#rebuild-the-combined-report)

**A correctly recovered PNG can still yield a valid but wrong ID after JPEG compression.** Of 268,793 JPEG reads with a correct PNG, 600 returned the wrong ID. Requiring spare BCH correction capacity and zero upper version bits reduced that count to 13. Those checks also discarded 10,168 correct reads. All 13 wrong IDs came from distinct source images.

Across **all 409,600 marked files**, Adobe detected 171,710 payloads. TrustMarkID rejected 4,052 as incompatible, recovered 166,818 exactly and accepted 840 wrong IDs from 770 sources. The remaining 237,890 attempts had no detection. Wrong IDs accounted for **0.2051% of attempts** and **0.5010% of accepted reads**. Applying both checks left 19 wrong IDs among 156,338 retained acceptances.

Download the [HTML file](TrustMarkID-recovery.html) and open it locally. Select a sample, type, embedded ECC scheme, family or encoding, then choose a rule to inspect the surviving cases. Search for seed `25008406` to compare the original and observed bits of a wrong ID that kept the same type and scheme. The page works offline.

## What each check buys

The current parser requires the protected scheme prefix to agree with the selector. The **upper** rule additionally requires raw bits 96–97 to equal `00`. The **spare** rule requires fewer corrections than the selected BCH scheme allows. **Both** requires both conditions. All comparisons replay the same accepted records offline. The CLI is unchanged.

The **all** sample includes every file, even when the marked PNG failed. The **verified** sample includes the seven JPEGs for each of 38,399 embeddings whose PNG recovered exactly under current validation. These embeddings cover 7,869 distinct source images. This subset excludes PNGs and overlaps the full sample. Its 268,793 reads yielded 127,971 correct IDs, 600 wrong IDs from 553 sources, 2,275 incompatible detections and 137,947 misses.

| Sample and rule | Correct lost | Loss | Wrong caught | Caught | Wrong kept | All kept | Wrong / kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| All · current | 0 | 0.00% | 0 | 0.00% | 840 | 167,658 | 0.5010% |
| All · upper | 3,533 | 2.12% | 270 | 32.14% | 570 | 163,855 | 0.3479% |
| All · spare | 7,649 | 4.59% | 806 | 95.95% | 34 | 159,203 | 0.0214% |
| All · both | 10,499 | 6.29% | 821 | 97.74% | 19 | 156,338 | 0.0122% |
| Verified · current | 0 | 0.00% | 0 | 0.00% | 600 | 128,571 | 0.4667% |
| Verified · upper | 3,395 | 2.65% | 166 | 27.67% | 434 | 125,010 | 0.3472% |
| Verified · spare | 7,436 | 5.81% | 581 | 96.83% | 19 | 120,554 | 0.0158% |
| Verified · both | 10,168 | 7.95% | 587 | 97.83% | 13 | 117,816 | 0.0110% |

Loss divides correct reads discarded by all correct reads. Catch rate divides wrong IDs removed by all wrong IDs. The last column divides wrong IDs kept by all retained acceptances. [Policy data](tables/policies.csv) also give residual wrong IDs per attempt and distinct affected sources. A zero denominator gives an undefined rate.

**Most of the reduction came from requiring spare capacity.** Adding the upper-bit check removed 15 of the remaining 34 wrong IDs at the cost of 2,850 more correct reads, or 190 per additional wrong ID removed. Within verified JPEGs the extra check removed 6 of 19 at a cost of 2,732 correct reads, about 455 per additional error removed. The value of that exchange depends on the consequences of a missed read and a wrong attribution.

## How JPEG quality changes the result

Each rule column gives **correct reads lost / wrong IDs caught**. The last column gives the residual wrong count after both checks. “No detection” means that Adobe returned no payload. “Incompatible” means that TrustMarkID rejected a detected payload. Exact recovery requires the original scheme, protected payload, type and value.

### All files

Every row contains 51,200 files. The PNG itself contributed 44 wrong IDs, three of which passed both checks. At JPEG quality 10, 118 of 349 accepted IDs were wrong. At quality 5, all 57 accepted IDs were wrong. Even after applying both checks, the sole retained result at quality 5 was wrong.

| File | No detection | Incompatible | Correct | Wrong | Upper L / C | Spare L / C | Both L / C | Wrong kept by both |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PNG | 12,555 | 202 | 38,399 | 44 | 117 / 11 | 141 / 41 | 243 / 41 | 3 |
| JPEG 75 | 12,768 | 210 | 38,167 | 55 | 164 / 19 | 124 / 54 | 275 / 55 | 0 |
| JPEG 50 | 13,502 | 224 | 37,431 | 43 | 389 / 14 | 542 / 42 | 919 / 42 | 1 |
| JPEG 30 | 20,282 | 346 | 30,468 | 104 | 1,028 / 27 | 2,179 / 100 | 3,065 / 102 | 2 |
| JPEG 20 | 33,818 | 538 | 16,641 | 203 | 1,131 / 51 | 2,952 / 195 | 3,826 / 198 | 5 |
| JPEG 15 | 44,771 | 732 | 5,481 | 216 | 658 / 50 | 1,601 / 208 | 2,039 / 210 | 6 |
| JPEG 10 | 49,969 | 882 | 231 | 118 | 46 / 58 | 110 / 114 | 132 / 117 | 1 |
| JPEG 5 | 50,225 | 918 | 0 | 57 | 0 / 40 | 0 / 52 | 0 / 56 | 1 |

### JPEGs with a correct PNG

Each row contains the same 38,399 embeddings, selected before applying either rule. At qualities 75 and 50 together, requiring spare capacity caught all six wrong IDs at a cost of 630 correct reads. Adding the upper-bit check increased that cost to 1,151 with no further gain. At lower qualities, some errors passed both checks.

| File | No detection | Incompatible | Correct | Wrong | Upper L / C | Spare L / C | Both L / C | Wrong kept by both |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| JPEG 75 | 346 | 3 | 38,049 | 1 | 155 / 0 | 95 / 1 | 241 / 1 | 0 |
| JPEG 50 | 1,046 | 15 | 37,333 | 5 | 387 / 0 | 535 / 5 | 910 / 5 | 0 |
| JPEG 30 | 7,843 | 120 | 30,361 | 75 | 1,026 / 13 | 2,170 / 72 | 3,054 / 73 | 2 |
| JPEG 20 | 21,348 | 314 | 16,563 | 174 | 1,127 / 34 | 2,935 / 169 | 3,805 / 170 | 4 |
| JPEG 15 | 32,274 | 499 | 5,434 | 192 | 654 / 39 | 1,591 / 187 | 2,026 / 187 | 5 |
| JPEG 10 | 37,429 | 636 | 231 | 103 | 46 / 46 | 110 / 101 | 132 / 102 | 1 |
| JPEG 5 | 37,661 | 688 | 0 | 50 | 0 / 34 | 0 / 46 | 0 / 49 | 1 |

Quality settings refer to one encoder using 4:2:0 chroma subsampling. Each JPEG was saved directly from the marked pixels. There were no successive recompressions.

## Why some wrong IDs survive

Adobe's 100 raw decisions contain a 96-bit protected codeword and a four-bit version field. The final two bits (98–99) choose the scheme. The protected payload begins with a copy of this selector and the type bits. A decoded packet can be internally consistent even if it differs from the embedding. The known embedding lets us measure two different distances.

- **Original errors** count disagreements between raw positions 0–95 and the embedded codeword, including undetected reads.
- **Re-encoding distance** counts disagreements between those positions and the codeword reconstructed from the decoded payload under the selected scheme. It equaled the reported correction count on every detection. It measures proximity to the recovered result.

In [the selector data](tables/selectors.csv), the final two decisions changed on 115,467 attempts. Of 2,638 detections that selected a different scheme, the parser rejected 2,502 and accepted 136 wrong IDs. Across all schemes, the recovered protected selector disagreed with the raw selector on 3,159 detections. All were incompatible. These two groups overlap.

| First difference from embedding | All wrong | Wrong among verified JPEGs | All passing both checks |
| --- | ---: | ---: | ---: |
| Scheme changed | 136 | 66 | 2 |
| Scheme matched, type changed | 96 | 53 | 3 |
| Scheme and type matched, value changed | 608 | 481 | 14 |
| Total | 840 | 600 | 19 |

Among the 840 wrong IDs, 570 had zero upper bits. In 517 cases the entire four-bit version field matched the original, and 461 of those also retained the original type. **Fourteen wrong IDs kept the original version field and type and still had spare capacity.**

### How much capacity was left?

The table groups accepted reads by the scheme **selected at decoding**. Each entry gives **correct / wrong** before extra checks. A read using three of four corrections belongs in the one-spare column.

| Selected ECC | Full | One spare | Two or more spare | Wrong passing both checks |
| --- | ---: | ---: | ---: | ---: |
| BCH_SUPER (8) | 1,794 / 0 | 2,010 / 0 | 59,719 / 0 | 0 |
| BCH_5 (5) | 1,103 / 14 | 1,262 / 2 | 22,503 / 0 | 0 |
| BCH_4 (4) | 3,093 / 241 | 3,847 / 11 | 48,727 / 0 | 7 |
| BCH_3 (3) | 1,659 / 551 | 2,555 / 21 | 18,546 / 0 | 12 |

Every one of the 34 wrong IDs with spare capacity had exactly one unused correction. Of those, 15 had nonzero upper bits. The remaining 19 came from 19 sources and comprised three PNGs, three JPEGs whose PNG failed detection and 13 JPEGs with a correct PNG. The absence of errors with two or more spare corrections describes this sample only. The [correction table](tables/corrections.csv) gives each occupied correction count, including zero, by encoding, type, embedded and selected scheme, outcome and upper bits.

### Three cases with correct PNGs

| Seed and file | Embedded | Accepted | Errors against original | Corrections used |
| --- | --- | --- | ---: | ---: |
| [25008406 · JPEG 30](ASCII6/cases.md#jpeg-30) | ASCII6 `5LIQKIQTXC` | ASCII6 `UDIQOYCVIS` | 11 | 3 of 4 |
| [25002990 · JPEG 30](UInt64/cases.md#jpeg-30) | UInt64 `6253187796535299674` | UInt64 `6253187796870827102` | 7 | 3 of 4 |
| [25005337 · JPEG 5](UInt36/cases.md#jpeg-5) | UInt36 `54221285426` | ASCII7 with control characters | 41 | 2 of 3 |

In the first two cases, all four version bits still matched the embedded `0010`. In the third case, both selector bits changed and the decoder switched from BCH_SUPER to BCH_3. The raw decisions were only two bits from the recovered codeword. The [case records](tables/survivors.csv) preserve both identifiers as JSON strings, including escape sequences.

## Where the errors occurred

The following tables group the full sample by the **embedded** type and scheme or the source family. Recovery is exact reads divided by files. The last two columns apply both checks. A source can contribute more than one file or appear in more than one group, so distinct wrong-source counts need separate unions.

| Type report | Files | Correct | Recovery | Wrong | Wrong sources | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [UInt36](UInt36/README.md) · [Review](UInt36/REVIEW.md) | 81,920 | 36,298 | 44.31% | 29 | 29 | 1,823 | 2 |
| [UInt64](UInt64/README.md) · [Review](UInt64/REVIEW.md) | 81,920 | 31,822 | 38.85% | 158 | 153 | 2,161 | 4 |
| [ASCII5](ASCII5/README.md) · [Review](ASCII5/REVIEW.md) | 81,920 | 32,960 | 40.23% | 256 | 248 | 2,181 | 4 |
| [ASCII6](ASCII6/README.md) · [Review](ASCII6/REVIEW.md) | 81,920 | 32,961 | 40.24% | 159 | 155 | 2,188 | 5 |
| [ASCII7](ASCII7/README.md) · [Review](ASCII7/REVIEW.md) | 81,920 | 32,777 | 40.01% | 238 | 233 | 2,146 | 4 |

| Embedded ECC | Files | Correct | Recovery | Wrong | Wrong sources | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BCH_SUPER | 143,360 | 63,523 | 44.31% | 46 | 45 | 3,287 | 2 |
| BCH_5 | 61,440 | 24,868 | 40.48% | 39 | 38 | 1,526 | 0 |
| BCH_4 | 143,360 | 55,667 | 38.83% | 270 | 262 | 3,773 | 6 |
| BCH_3 | 61,440 | 22,760 | 37.04% | 485 | 432 | 1,913 | 11 |

BCH_3 accounted for 485 of the 840 wrong IDs on 61,440 of the 409,600 files. Two wrong IDs embedded with BCH_SUPER passed both checks because decoding selected weaker schemes. Every accepted result that **selected** BCH_SUPER was correct here.

UInt36 always uses BCH_SUPER and UInt64 always uses BCH_4. Those two groups also contribute all 10,240 seeds each, while each text scheme draws one quarter per type. The text lengths and alphabets depend on type and scheme. Differences between rows reflect this mix as well as ECC.

### Matched text comparisons

Each row compares 81,920 pairs with the same source, embedded ECC and encoding. “Left only” and “right only” count pairs where exactly one member had the named outcome. Correct and wrong are separate comparisons. For example, a correct left result and an incompatible right result count as left-only correct and neither wrong.

| Left / right | Both correct | Left only correct | Right only correct | Both wrong | Left only wrong | Right only wrong |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ASCII5 / ASCII6 | 30,369 | 2,591 | 2,592 | 2 | 254 | 157 |
| ASCII5 / ASCII7 | 30,274 | 2,686 | 2,503 | 5 | 251 | 233 |
| ASCII6 / ASCII7 | 30,217 | 2,744 | 2,560 | 3 | 156 | 235 |

ASCII5 and ASCII6 differed by just one correct read in aggregate, yet in 5,183 pairs only one recovered correctly. ASCII6 returned 97 fewer wrong IDs. Of that difference, 90 came from BCH_3 (110 versus 200). With both checks, ASCII6 kept five wrong IDs and ASCII5 kept four. The [paired tables](tables/pairs.csv) include each quality and scheme. Verified comparisons require correct PNGs for both members, leaving 53,305, 53,214 and 53,102 JPEG pairs respectively.

### Source family

| Family | Files | Correct | Recovery | Wrong | Wrong sources | Correct lost | Wrong kept |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| rings | 102,400 | 59,625 | 58.23% | 212 | 192 | 4,353 | 6 |
| shapes | 102,400 | 61,287 | 59.85% | 168 | 164 | 2,991 | 4 |
| text | 102,400 | 45,479 | 44.41% | 220 | 196 | 2,949 | 3 |
| texture | 102,400 | 427 | 0.42% | 240 | 218 | 206 | 6 |

Texture images behaved differently even before JPEG compression. Only 246 of 12,800 marked texture PNGs recovered exactly. **All 44 wrong PNG reads came from texture images.** Across all formats, 240 of 667 accepted texture reads were wrong. The combined rule left 221 correct and six wrong. Restricting JPEGs to correct PNGs admitted just 1,722 texture files from 189 seeds, with two wrong IDs, both removed. This change in the mix of images helps explain why the verified results differ from the unconditional results.

## Unmarked control

The [previous unmarked series](../synthetic_false_positives/2026-12-19-07-unmarked-jpeg-series/README.md) contributes one set of 81,920 files from the same 10,240 sources. Adobe detected 1,645 payloads from 1,529 sources. The parser rejected 1,542 and accepted 103, each on a different source. The [control table](tables/controls.csv) counts the original series once, separately from the marked readings.

| Rule | False acceptances | Per 81,920 files |
| --- | ---: | ---: |
| Current | 103 | 0.1257% |
| Upper | 17 | 0.0208% |
| Spare | 4 | 0.0049% |
| Both | 0 | 0.0000% |

The unmarked data informed the proposed checks. Zero observed false acceptances on that sample cannot establish a zero false-acceptance rate. Marked images also admit a different failure mode. A damaged packet can decode to a plausible alternative even when much of the embedded structure survives.

## Design, verification and limits

The [measurement protocol](plan/FEATURE-SPEC.md) defines the sampling, JPEG settings, packet comparisons and exclusions. [Adobe TrustMark 4c60b9f](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac) ran on CPU with model P, binary mode, ECC enabled and strength 1.5. Each of the 10,240 synthetic 512 × 512 RGB sources contributed five fresh embeddings. The four families each supplied 2,560 sources. Text schemes used disjoint, reproducible quarters of 640 per family, matched across text types. The production codec confirmed the strongest fitting scheme for every planned ID. Each of 51,200 marked images produced eight files, reopened separately.

The [five phases](plan/FEATURE-PLAN.md) covered 14 type and scheme combinations in 140 blocks. The audit replayed every packet and regenerated every wrong case to check its image digest, raw decisions, metrics and outcome. Checks and repeat reads are excluded from the primary counts. An independent recount verified the [outcomes](tables/outcomes.csv), policy denominators, matched pairs, selector and correction counts, case lists and control series. The [final review](ASCII7/REVIEW.md) records the checks. Each type directory contains its observations, environment records and audit evidence.

The sampling unit is the original source. The 40 files per source are related observations. The reported rates describe this particular mix of synthetic images, fixed identifier lengths, restricted alphabets and quality settings. They do not predict performance on photographs, cascaded transformations, overwritten or removed marks, other models or other strengths. Neither rule proves identity. No production threshold was selected.

[Rebuild the tables and offline report](../../../../tools/recovery/README.md#rebuild-the-combined-report) with the standard library and the archived records. From this report directory, run `sha256sum -c SHA256SUMS.txt` to verify the [file manifest](SHA256SUMS.txt). The [task record](plan/FEATURE-TASKS.md) links the individual measurements and phase reviews.
