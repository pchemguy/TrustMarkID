# TrustMark watermark recovery and false positives

19 December 2026 · Evidence review for TrustMarkID · [Papers](#papers-and-further-development) · [Packet replay](selector-replay.md) · [Results](evidence.json) · [BibTeX](papers.bib)

**The last two bits of Adobe's 100-bit packet select the BCH error-correction scheme. BCH protects neither bit.** A single error there can cause rejection even when the first 98 bits are perfect. It can also lead to a different accepted identifier. In a controlled packet test, flipping bit 98 changed UInt36 `742` into UInt64 `199352767977`. Both pass TrustMarkID's format checks under their respective schemes.

| Question | Best available evidence | Limit |
| --- | --- | --- |
| [1. Are the scheme bits protected?](#1-which-bits-does-bch-protect) | Adobe appends the version field after computing parity and excludes it from correction. | The original papers did not evaluate BCH. |
| [2. What happens if the scheme changes?](#2-what-happens-when-the-selector-changes) | Python can reject or accept a wrong payload. Adobe's Rust tests also show the intended recovery path after an initial rejection. | The published image records omit the actual selector. Packet replay narrows the possibilities. |
| [3. Does an earlier mark survive overwriting?](#3-can-the-first-watermark-be-read-after-overwriting) | For B and Q, a two-mark study reports 0% exact first-message recovery for all four pairings. | No matched P-on-P comparison of exact first-ID recovery with and without removal was found. |
| [4. Does removal erase the mark?](#4-can-the-original-watermark-still-be-detected-after-removal) | WARP reports about 5% detection of the original signal after TrustMark-RM at a calibrated threshold. | The fraction retaining the complete original model P identifier is unknown. |
| [5. How much damage can a mark tolerate?](#5-what-survives-partial-image-damage) | For P at strength 1.5, the correct payload survived 85/85 centre crops retaining 90% of each side and 0/85 retaining 70%. | Cropping changes alignment. Painting over the same area is a different experiment. |
| [6. How often do unmarked images test positive?](#6-how-often-do-unmarked-images-test-positive) | A public benchmark found 7/340 blind model P positives. TrustMarkID accepted 35/20,480 unmarked synthetic files in the project study. | Different populations and acceptance rules make the rates non-interchangeable. |

## Reading the results

The target configuration is Adobe TrustMark model P, binary input and output, error correction (ECC) enabled and embedding strength 1.5. See the [TrustMarkID model adapter](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/src/tmid/model_p.py#L93-L131). Other variants and metrics are identified below. Let A be the original message and B a different message. **Exact recovery** requires the full decoded payload to equal A, including its length. For a TrustMarkID identifier, compare type and value as well.

A **blind detection** means the decoder accepts some payload without knowing A. A **known-message test** compares the extracted bits with A at a specified threshold. **Bit accuracy** is the fraction of matching bits. Only an exact comparison establishes that the original payload was returned. This distinction matters most after removal, where a positive can be an unrelated payload.

This targeted review covers the original preprint and conference paper, work extending or testing TrustMark, Adobe's published format and source, and public benchmark records. It distinguishes published measurements from the new calculations below. No new images were embedded or processed for this review.

## 1. Which bits does BCH protect?

The neural network carries all 100 bits. The BCH code operates on the data and parity occupying positions 0 through 95. Adobe writes a four-bit version field after them. Positions 96 and 97 are reserved and ignored by the Python decoder. Positions 98 and 99 select the scheme. All positions here are zero-based, left to right.

| Selector | Adobe scheme | Data positions | Parity positions | Data + parity | Correctable errors with the right scheme |
| --- | --- | --- | --- | ---: | ---: |
| `00` | `BCH_SUPER` | 0–39 | 40–95 | 40 + 56 | 8 |
| `01` | `BCH_5` | 0–60 | 61–95 | 61 + 35 | 5 |
| `10` | `BCH_4` | 0–67 | 68–95 | 68 + 28 | 4 |
| `11` | `BCH_3` | 0–74 | 75–95 | 75 + 21 | 3 |

Every two-bit pattern names a legal scheme. A one-bit selector error therefore always chooses a different data length, parity boundary and BCH decoder. The selected decoder has no invalid selector pattern to flag. A parity error inside the first 96 bits is a different event and is normally correctable within the indicated radius.

### What the publications establish

- [Bui, Agarwal and Collomosse, 2023, §4.6](https://arxiv.org/pdf/2311.18297#page=8) discuss BCH as a way to trade payload capacity for error correction. Their [ICCV 2025 paper, Practical Uses and Limitations](https://openaccess.thecvf.com/content/ICCV2025/papers/Bui_TrustMark_Robust_Watermarking_and_Watermark_Removal_for_Arbitrary_Resolution_Images_ICCV_2025_paper.pdf#page=8) explicitly excludes BCH from the reported results. Neither experiment measures selector protection.
- [Collomosse et al., IEEE Computer Graphics and Applications, 2024, discussion near Table 1](https://collomosse.com/pubs/Collomosse-IEEECGA-2024.pdf#page=5) illustrate four-error correction with 28 parity bits and 72 information bits. The example omits the four-bit version overhead. Adobe's implemented `BCH_4` capacity is 68 bits.
- [Kazempourradi, Mojtahedi and Mohseni, 2026, Table 1 note and §3.3.7](https://arxiv.org/html/2610.04151v1) distinguish the 61 data bits, 35 BCH parity bits and four version bits in `BCH_5`. They score all 100 transmitted bits and separately test exact recovery of the 61 data bits. This is the closest research description found. It does not specify which bytes enter BCH.
- [Adobe's published package documentation, TrustMark Data Schema → Payload encoding](https://pypi.org/project/trustmark/0.6.3/#description) distinguishes the protected payload, parity and version field, and assigns two version bits to the scheme. Adobe's [schema table](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/README.md#L105-L114) supplies the mapping and [configuration guide](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/CONFIG.md#L49-L60) supplies the capacities.

I found no research paper explicitly testing protection of those two positions in isolation. The implementation supplies the decisive evidence. The [TrustMarkID payload specification](../../spec/PAYLOAD.md#framing) also states the distinction explicitly.

### Where to verify it in Adobe's code

| Source at Adobe revision `4c60b9f` | What to inspect |
| --- | --- |
| [Python encoder, lines 118–148](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L118-L148) | Line 119 sets aside the version field. Line 132 calls `encode(padded_data)`. Lines 142–144 create the version bits and append them after the data and parity. |
| [Python packet split, lines 60–100](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L60-L100) | With [four version bits](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L17-L24), line 64 reads the last two. Every parity slice ends at 96, exclusive. |
| [Python correction, lines 166–212](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L166-L212) | Line 188 passes only the selected data and parity to `bch_decoder.decode(data, ecc)`. The four version bits, including the selector, never enter this call. |
| [Python self-test, lines 259–273](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L259-L273) | Its random corruption indices run from 0 to 95 inclusive. This test never corrupts the selector. |
| [Rust encoder, lines 88–107](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/rust/src/bits.rs#L88-L107) | Independently computes parity on data before appending the version string. |

## 2. What happens when the selector changes?

Three outcomes matter. An initial rejection may end decoding or trigger a retry. A retry can recover A. A wrong scheme can also produce a valid-looking decode immediately, in which case a retry policy triggered only by failure never runs.

| Implementation | Decision for one extracted 100-bit packet |
| --- | --- |
| [Adobe Python](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L441-L458) | Tries the indicated scheme once. Additional image crops or rotations can produce new packets. An overall failure returns an empty result, `False` and `-1`. |
| [Adobe Rust](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/rust/src/bits.rs#L131-L173) | On rejection, tries the other versions until one succeeds. The [paired tests](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/rust/src/bits.rs#L382-L400) expect the same 61-bit message after a data-bit flip and after adding a selector flip from `01` to `11`. |
| [Adobe JavaScript](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/js/tm_datalayer.js#L24-L51) | On rejection, tries alternatives numbered 0, 1 and 2, skipping the initial version. Scheme 3 is absent from the fallback loop. |

The [July 2024 Python change](https://github.com/adobe/trustmark/commit/b4873f80679d8239c002b002decf096e436a6dd9) explicitly discusses possible version-bit corruption and introduced fallback. The [October 2025 change](https://github.com/adobe/trustmark/commit/8281b1d8b0db9c3aa0775d3bfd584ccc55b6b965) removed that Python path. I replayed the two Rust test inputs through both Python revisions in the [packet study](selector-replay.md). Python recovered the first message and rejected the second. I inspected the Rust assertions without running the Rust suite.

### Evidence in published image records

The [open benchmark](https://arxiv.org/html/2610.04151v1) used 85 source images and `BCH_5`. I reanalysed its [released model P records](https://github.com/Original-Pictures/soft-bindings-benchmark/tree/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/results-gpu/image). At strength 1.5, **115 observations matched 99 of 100 transmitted bits**. Of these, 113 recovered A and two failed. The benchmark publishes the match count, detection flag and exact-match flag. It discards the decoded scheme and individual error positions.

| Model P input | Observed result | Inference from exhaustive packet replay |
| --- | --- | --- |
| `davide-ragusa-716.png`, JPEG 60, strength 1.5 | 99/100, rejected | Only an error at 98 or 99 reproduces rejection. |
| `0804.png`, brightness ×1.2, strength 1.5 | 99/100, rejected | Only an error at 98 or 99 reproduces rejection. |
| `kodim24.png`, JPEG 60, strength 1.5 | 96/100, accepted wrong payload | All 12,126 compatible four-error patterns select `11` or `10`. |
| `kodim20.png`, JPEG 75, strength 0.8 | 97/100, accepted wrong payload | All 373 compatible three-error patterns select `11`. |

These inferences depend on the released message generator and locked Adobe code. The released data omit the error positions. For each row, restoring `01` would leave at most three errors in the protected block, within the five-error correction radius. The [replay note](selector-replay.md) gives the full denominators, the other single-error cases and the distinction between observed and enumerated outcomes.

### What the protected copy in TrustMarkID catches

TrustMarkID [writes](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/src/tmid/codec.py#L70-L82) a second copy of the selector in the protected `sstt` prefix and [checks it after correction](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/src/tmid/codec.py#L145-L156). The [live mismatch test](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/tests/test_live.py#L155-L200) checks rejection of deliberately inconsistent frames. It does not simulate a selector flip after encoding a consistent frame.

In a separate test of 4,096 intact IDs, I replaced only the outer selector with each of its three alternatives. With Adobe `4c60b9f`, 225 of the 12,288 altered packets passed Adobe's decoder. TrustMarkID rejected 224 of those and accepted one different ID. For `742`, the wrong BCH decoder changed the protected copy itself. The corrected prefix then agreed with the damaged selector. The [two complete packets](selector-replay.md#one-bit-two-valid-ids) show why.

The example establishes possibility. It gives no estimate of how frequently real images produce such an error. The [saved-file verification path](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/src/tmid/operations.py#L74-L87) compares the expected type and value and would reject the substitution. A blind read lacks that reference.

## 3. Can the first watermark be read after overwriting?

The closest direct test is [Petrov et al., §3 and Table 1](https://openreview.net/pdf?id=jUokwqdemZ#page=3). They applied two secrets sequentially without an intervening remover and measured exact recovery of each secret across 1,020 Adobe Stock samples.

| Embedding order | Exact first secret | Exact second secret |
| --- | ---: | ---: |
| TrustMark-B → TrustMark-B | 0% | 91% |
| TrustMark-Q → TrustMark-Q | 0% | 90% |
| TrustMark-B → TrustMark-Q | 0% | 94% |
| TrustMark-Q → TrustMark-B | 0% | 95% |

These are the paper's rounded percentages. A result of 0% does not establish that every trace of A vanished. A decoder that returns only one message can report B even if the image still contains some evidence for A. The paper does not test removing B and then trying to recover A.

[WARP, §5.3 and Figure 5(a)](https://arxiv.org/html/2609.40031v1) independently tests a random second embedding on DiffusionDB. The TrustMark row and TrustMark column intersect at **0.00** for detection of the first mark at a 0.01% false-positive rate. This is a rounded, thresholded result. [Signpost Watermarking, Table 2(a)](https://arxiv.org/html/2608.10091v1) supplies a useful boundary for P. When another method overlays a P watermark, the first mark's bit accuracy is 0.723 under ZOETROPE and 0.988 under the authors' method. The P-on-P cell is empty.

The original authors tested repeated random watermarking **with and without intervening removal**. See [the preprint, §4.4 and Figures 3 and 7](https://arxiv.org/pdf/2311.18297#page=7) and [the ICCV paper, §4.4 and Figures 3(f) and 5](https://openaccess.thecvf.com/content/ICCV2025/papers/Bui_TrustMark_Robust_Watermarking_and_Watermark_Removal_for_Arbitrary_Resolution_Images_ICCV_2025_paper.pdf#page=7). The illustrated runs use 1, 5 and 10 embeddings. Removal improves visual quality and the reported bit accuracy changes little between the two procedures. The study does not report exact recovery of the first ID after each later mark. In particular, it does not compare the survival of A after A → B and A → remove → B for P at 1.5.

## 4. Can the original watermark still be detected after removal?

The strongest evidence for a residual signal comes from a test that knows the original message. The evidence for returning the exact original identifier is much thinner.

| Source | Observation after one removal | Interpretation |
| --- | --- | --- |
| [Bui et al., ICCV §4.4 and Table 3](https://openaccess.thecvf.com/content/ICCV2025/papers/Bui_TrustMark_Robust_Watermarking_and_Watermark_Removal_for_Arbitrary_Resolution_Images_ICCV_2025_paper.pdf#page=7) | At embedding factor 1.0, ReMark reduced mean original-bit accuracy from 0.970 to 0.553. PSNR after removal was 48.48 dB. | Mean agreement remained above 0.5. That average cannot tell us how many messages were intact. |
| [WARP, Figure 4(b)](https://arxiv.org/html/2609.40031v1) | On DiffusionDB the TrustMark row under TrustMark-RM reads **0.05** for the true-positive rate at 0.01% false positives. | Some original marks remained detectable by similarity to the known message. |
| [WARP, Figures 11 and 12](https://arxiv.org/html/2609.40031v1) | On MS-COCO the same pair gives mean bit error 0.48 and word error 1.00, rounded, across 1,000 images. | A single wrong bit spoils an exact raw word. This measures a different dataset and decision rule from Figure 4(b). |
| [TrustMarkID milestone 4.2](../phases/4/4.2.md#verification) | Fresh reads were negative for the saved PNG and JPEG charts and for a separate photographic example. | Three model P examples at default embedding strength provide a functional check. The controlled positive cases exercised status handling. |

The original preprint calls the remover TrustMark-RM and the conference paper calls it ReMark. The [benchmark wrapper](https://github.com/ispras/wibe/blob/b6e0e4fbc0125210a4cf67d7ea342e19a84aa61b/src/wibench/image/algorithms/trustmark/wrapper.py#L90-L99) disables ECC and the [remover wrapper](https://github.com/ispras/wibe/blob/b6e0e4fbc0125210a4cf67d7ea342e19a84aa61b/src/wibench/image/attacks/trustmark_rm/trustmark_rm.py#L18-L27) defaults to Q. The WARP figures cannot supply a model P post-BCH survival rate. Adobe's [own Python demonstration](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/test-decode.py#L58-L69) checks detection and equality of the scheme after removal. It does not compare the recovered data with A. A positive under the same scheme could carry an unrelated message.

### Repeated random or zero embeddings

I found repeated embedding experiments and tests of removal, but no study that selected cases **where A remained readable after removal**, then measured the survival of A after successive independent random or all-zero embeddings. WARP's second random message is a single overwrite on an already marked image. The original repeated-embedding experiments track the new mark and image quality.

A raw all-zero data field is itself a legitimate BCH input. In the packet checks all four encoders produced 96 zero data and parity bits followed by their version suffix. Each decoded successfully. The TrustMarkID integer `0` also has a type prefix, so it is a different input. An experiment should distinguish these conditions from leaving the image alone and should score the old A separately from the replacement.

## 5. What survives partial image damage?

### Exact model P results

[Kazempourradi et al., Table 4](https://arxiv.org/html/2610.04151v1) give 0.998 raw bit accuracy and 1.000 exact payload recovery at JPEG quality 75 for P, strength 1.5, `BCH_5`. Across all 14 non-identity transformations, mean exact recovery was 0.841. The following counts come from my aggregation of the [individual records](https://github.com/Original-Pictures/soft-bindings-benchmark/blob/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/results-gpu/image/trustmark-P_at_1.5.json.gz). Each row uses the same 85 source images. The 61-bit strings are benchmark payloads without TrustMarkID framing.

| Operation | Exact A | Other accepted payload | Rejected |
| --- | ---: | ---: | ---: |
| Untouched marked image | 85 | 0 | 0 |
| JPEG quality 75 | 85 | 0 | 0 |
| JPEG quality 60 | 82 | 1 | 2 |
| JPEG quality 50 | 78 | 0 | 7 |
| Brightness ×1.2 | 76 | 0 | 9 |
| Centre crop retaining 90% of each side | 85 | 0 | 0 |
| Centre crop retaining 70% of each side | 0 | 3 | 82 |
| Centre crop retaining 50% of each side | 0 | 2 | 83 |

Retaining 70% of each side keeps 49% of the area. Cropping also rescales or shifts features relative to the detector. A solid mask covering 51% of the pixels leaves the coordinate frame intact. The [model P settings](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L115-L118) and [image preparation](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L201-L241) make the central square especially important. For a wide image, damage to an outside margin may miss the region the decoder sees.

### Noise, pasted content and missing regions

| Test | TrustMark result | What it measures |
| --- | --- | --- |
| [Original preprint, Figure 5 and Appendix A.2, Table 6](https://arxiv.org/pdf/2311.18297#page=13) | The authors vary noise severity, including Gaussian standard deviations 0.02, 0.04 and 0.08 in the simulation settings. | Training and robustness settings. These are not model P recovery probabilities. |
| [SERUM, Table 1, SD 2.1 row](https://proceedings.iclr.cc/paper_files/paper/2026/file/7444ca5ef9b57c70fb2b91b90e9583a0-Paper-Conference.pdf#page=6) | True-positive rates of 86.96% for Gaussian noise σ = 0.1, 14.80% for 5% salt-and-pepper corruption and 0.42% for 64% random drop. | Thresholds recalibrated per perturbation to 1% false positives. The text describes pixel loss and Figure 7 illustrates a patch. The geometry is ambiguous. |
| [VeriOrigin, Table 4](https://arxiv.org/abs/2611.30523) | On already tampered TGIF2 images, bit accuracy of 0.840 fell to 0.798, 0.746 and 0.672 after adding 0.5%, 1% and 2% salt-and-pepper noise. | A dose response in mean bit accuracy. The baseline already includes tampering. |
| [Watermark Anything, §5.3 and Table 2(a)](https://arxiv.org/html/2411.07231v2) | For TrustMark-C on COCO, blind detection fell from 99.8% to 39.4% after LaMa repainted about 30% of each image on average. Bit accuracy remained 83.2%. | The study uses the 40-bit variant and scores 32 payload bits. It also reports a 2.88% false-positive rate. |
| [Watermark Anything, Appendix E.3, Table 7](https://arxiv.org/html/2411.07231v2) | When only 10% of a composite carried the watermark, detection was 2.0% on the original background and 1.3% on another image. | A surviving marked patch is pasted onto an unmarked background. These rates are near or below the reported blind false-positive rate. |

The last paper's Table 2(a) lists 83.2% detection for the combined splicing column, inconsistent with the two detailed Table 7 entries. The table above gives the individual entries without treating the summary as a third experiment. [WARP, Figure 7](https://arxiv.org/html/2609.40031v1) also sweeps Gaussian noise and compares theory with empirical threshold calibration using 5,000 marked images and 100,000 unmarked controls.

Three extensions address related problems. [SyncSeal, Table 4](https://arxiv.org/html/2509.15208v1) raises TrustMark bit accuracy on its `Crop 0.5` condition from 0.53 to 0.92 by restoring alignment. [NRGMark, Table 1 and Figure 5](https://collomosse.com/pubs/Agarwal-WACV-2026.pdf) localizes watermarked regions inside composites. [TAILOR, Appendix C](https://arxiv.org/abs/2610.00780v2) repeats one TrustMark codeword in four tiles and searches overlapping windows. Each changes how the mark is embedded or located. None establishes a damage limit for the stock P reader.

**Open question.** I found no controlled model P study varying the area, number and location of pasted image fragments, solid spots and irregular masks while measuring exact ID recovery. A useful comparison would keep the canvas fixed, record coverage inside the central square, and match one contiguous patch against many small patches of the same total area. Include both real image fragments and solid fills.

## 6. How often do unmarked images test positive?

A reader can accept *some* codeword on an unmarked image while failing a test for *one particular* expected mark. These events have different denominators and consequences.

| Population and test | False positives | Interpretation |
| --- | ---: | --- |
| [Open benchmark, Table 8 and Figure 10](https://arxiv.org/html/2610.04151v1), P blind detector | 7/340 (2.06%) | Five of 85 source images triggered at least once across four views each. |
| Same observations, expected message | 0/340 | The test required at least 74 of 100 bits to match a known key. Zero observed matches leaves uncertainty about rare events. |
| [Watermark Anything, Table 2(a)](https://arxiv.org/html/2411.07231v2), C blind detector | 2.88% | Different variant and corpus. |
| [TrustMarkID independent synthetic sets](../synthetic_false_positives/2026-12-19-02-independent-seeds/README.md), Adobe P | 513/20,480 (2.505%) | Adobe accepted a candidate on an unmarked file. |
| Same synthetic files after TrustMarkID validation | 35/20,480 (0.171%) | 13 PNG and 22 JPEG files produced valid-looking false IDs. |

In the benchmark data, four of the seven P detections occurred on untouched unmarked images, one after JPEG 75, two after half-size resizing and none after the 70% crop. Thus the untouched-only result is **4/85** and the any-view result is **5/85**. The strength settings share these negative controls. Counting them again would overstate the sample size.

The [project report](../synthetic_false_positives/README.md) pairs PNG and JPEG exports for each of 10,240 synthetic sources. Its source-level acceptance was 35/10,240 (0.342%). The separate fixed-seed reruns check reproducibility and are excluded. Among the [35 false IDs](../synthetic_false_positives/2026-12-19-02-independent-seeds/audit/accepted.csv), three reported zero corrected bits. A low correction count alone cannot establish that a mark is genuine.

The figures apply to their specific datasets and decoder revisions. [Adobe changed Python BCH validation in November 2026](https://github.com/adobe/trustmark/commit/d513671a8f22d89fd943ce39da6baff787a5ac45). The [packet replay](selector-replay.md) compares the old and later data layers on matched altered packets. It does not re-estimate either study's image false-positive rate.

## What a follow-up experiment should record

Use a fixed decoder revision and paired sources. Confirm exact A immediately after the first embedding. Keep an unmarked version of each source and apply the same edits and save settings to it. Record whether a test compares an expected payload or asks the decoder for any payload.

| Experiment | Comparisons | Essential output |
| --- | --- | --- |
| Selector corruption | Both single flips, both together, reserved-bit controls and matched data or parity flips | Raw selector, forced original-scheme result, blind result and exact payload |
| Overwriting | A → B and A → remove → B, then remove B in each arm | Exact A, exact B, other accepted result and rejection at every step |
| Removal survivors | A → remove, then no change, another removal, random replacement or zero replacement | Unconditional survival of A and survival conditional on the first removal failing |
| Local damage | Noise, pasted clips, solid shapes and irregular masks at matched coverage | Area in the model P square, exact A, blind positives and paired unmarked controls |

For every condition, save the raw 100 bits before BCH, decoded length, corrected data, returned scheme and decoder status. Record an incompatible TrustMarkID frame separately from an Adobe rejection. If several schemes or crops are tried, apply that same search to the unmarked controls. Repeated attempts can change the overall false-positive rate.

## Papers and further development

The [BibTeX collection](papers.bib) has 13 entries with source links and pointers to the relevant sections. The 2023 preprint and 2025 ICCV paper are two versions of the original work. The other entries include technical background, extensions and independent evaluations.

| Publication | Relevance |
| --- | --- |
| [TrustMark: Universal Watermarking for Arbitrary Resolution Images](https://arxiv.org/pdf/2311.18297) | Bui et al. · Original preprint 2023. Sections 4.4 and 4.6, Table 3, Figures 3 and 7, Appendix A.2 and Table 6. |
| [TrustMark: Robust Watermarking and Watermark Removal for Arbitrary Resolution Images](https://openaccess.thecvf.com/content/ICCV2025/papers/Bui_TrustMark_Robust_Watermarking_and_Watermark_Removal_for_Arbitrary_Resolution_Images_ICCV_2025_paper.pdf) | Bui et al. · ICCV 2025 · [DOI](https://doi.org/10.1109/ICCV51701.2025.01731). Section 4.4, Table 3, Figures 3(f) and 5, Practical Uses and Limitations. |
| [To Authenticity, and Beyond! Building Safe and Fair Generative AI Upon the Three Pillars of Provenance](https://collomosse.com/pubs/Collomosse-IEEECGA-2024.pdf) | Collomosse et al. · IEEE CG&A 2024 · [DOI](https://doi.org/10.1109/MCG.2024.3380168). BCH capacity example near Table 1. |
| [Watermarks and Fingerprints as Soft Bindings for Content Provenance: An Open-Licence Benchmark for Images, Audio and Video](https://arxiv.org/html/2610.04151v1) | Kazempourradi et al. · arXiv 2026. Table 1 note, Section 3.3.7, Tables 4 and 8, Figure 10. Source of the model P replay records. |
| [On the Coexistence and Ensembling of Watermarks](https://openreview.net/pdf?id=jUokwqdemZ) | Petrov et al. · ICLR workshop 2025. Section 3 and Table 1. Exact first and second secrets for pairs of watermarking methods. |
| [WARP: A Unified Benchmark for Invisible Image Watermarking — Robustness and Protection Against Attacks](https://arxiv.org/html/2609.40031v1) | Abud et al. · ACM Multimedia 2026 · [DOI](https://doi.org/10.1145/3767308.3835888). Section 5.3 and Figures 4(b), 5(a), 7, 11 and 12. Thresholded detection, bit and word errors. |
| [Signpost Watermarking: Joint Optimization for Visual Watermark Coexistence](https://arxiv.org/html/2608.10091v1) | Agarwal et al. · arXiv 2026. Table 2(a). TrustMark-P as the first watermark with a second method overlaid. |
| [Watermark Anything with Localized Messages](https://arxiv.org/html/2411.07231v2) | Sander et al. · ICLR 2025. Section 5.3, Appendices D.3, D.4 and E.3, Tables 2(a) and 7. Splicing, inpainting and blind false positives. |
| [SERUM: Simple, Efficient, Robust, and Unifying Marking for Diffusion-based Image Generation](https://proceedings.iclr.cc/paper_files/paper/2026/file/7444ca5ef9b57c70fb2b91b90e9583a0-Paper-Conference.pdf) | Kociszewski et al. · ICLR 2026. Table 1 and Figure 7. Thresholded detection under noise and pixel loss. |
| [VeriOrigin: A Proactive Image Protection Framework for Provenance, Tamper Localization, and Lossless Recovery](https://arxiv.org/abs/2611.30523) | Chen et al. · arXiv 2026. Table 4. TrustMark bit accuracy on tampered images and added noise. |
| [Geometric Image Synchronization with Deep Watermarking](https://arxiv.org/html/2509.15208v1) | Fernandez et al. · arXiv 2025. Table 4. TrustMark bit accuracy with and without SyncSeal. |
| [NRGMark: Localized Watermarking for Energy Transparency in Images](https://collomosse.com/pubs/Agarwal-WACV-2026.pdf) | Agarwal et al. · WACV 2026 · [DOI](https://doi.org/10.1109/WACV61042.2026.00751). Table 1 and Figure 5. Regional localization and recovery in a composition. |
| [Made to Measure: Designing Image Watermarks to Specification](https://arxiv.org/abs/2610.00780v2) | Li et al. · arXiv 2026. Appendix C. TrustMark tiling and overlapping search windows in TAILOR. |
