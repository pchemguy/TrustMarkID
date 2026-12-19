# BCH validation and the meaning of zero corrections

[Experiment index](../README.md) · [All changed detections](evidence/changes.csv) · [Counts and source revisions](evidence/results.json) · [Replay script](replay.py)

**A successful response with zero reported corrections can come from a failed error search in Adobe TrustMark 0.9.2.** In three accepted unmarked images the decoder needed two error locations, found none and returned success. Direct calls to Adobe's BCH implementation reproduce this result without TrustMarkID's statistics code.

## Replay results

The comparison uses archived 100-bit model decisions from [the fixed controls](../2026-12-19-01-fixed-seed/README.md) and [the independent sets](../2026-12-19-02-independent-seeds/README.md). Each fixed run has the same readings, so only run 01 contributes. The independent results include all ten sets. Detection means that Adobe returned a candidate. Acceptance also requires valid TrustMarkID framing. Every image is unmarked.

| Dataset | Files | Adobe 0.9.2 detections | Corrected detections | 0.9.2 accepted | Corrected accepted |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fixed | 2,048 | 62 | 55 | 5 | 5 |
| Independent | 20,480 | 513 (2.505%) | 428 (2.090%) | 35 (0.171%) | 31 (0.151%) |

No new candidate appeared. Each retained candidate had exactly the same scheme and payload. In the independent set 19 rejected packets had a degree-two locator polynomial with no roots. The other 66 corrections touched artificial data padding. In the fixed set these counts were one and six. Every rejected packet had a discrepancy between reported corrections and re-encoding distance. None of the retained detections had one.

## What the two counts measure

A raw packet consists of a data field, its BCH parity and four unprotected version bits. The data and parity fields together occupy 96 bits. The last two version bits select the scheme. TrustMarkID [reads the locations](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/src/tmid/model_p.py#L156-L169) recorded by the BCH decoder during this inference. An empty list gives a correction count of zero.

**Re-encoding distance** is the number of differing bit positions between the original 96 hard decisions and the codeword obtained by encoding Adobe's recovered binary payload under the same scheme. Keep the entire payload, including the prefix, end bit and padding. Exclude all four version bits. This operation only regenerates parity in memory. It neither embeds a watermark in the image nor encodes the displayed identifier again.

For a consistent correction, the distance equals the number of corrected positions and is within the scheme limit. A valid codeword can still arise from an unmarked image. The distance cannot measure corruption relative to a known original when no watermark was embedded.

### Worked example from independent run 03

In [0769.jpg](../2026-12-19-02-independent-seeds/runs/run-03/README.md) all 75 BCH_3 data bits were unchanged. The 21 parity bits alone account for the discrepancy.

| Field | Bits |
| --- | --- |
| Received parity | `011111111100101100100` |
| Parity computed from the returned payload | `110100101011100111100` |
| Exclusive OR | `101011010111001011000` |

Eleven ones in the last row give a distance of 11. BCH_3 can correct at most three positions. The decoder reported zero. The ignored version bits do not enter the comparison.

## Where the failure occurs

A [matching parity check](https://github.com/adobe/trustmark/blob/4a1a3ce97b3f81bb00b73bed4512038171508f87/python/trustmark/bchecc.py#L160-L190) legitimately returns zero. When parity disagrees, the decoder constructs a polynomial whose roots identify error locations. The [root finder](https://github.com/adobe/trustmark/blob/4a1a3ce97b3f81bb00b73bed4512038171508f87/python/trustmark/bchecc.py#L94-L150) can return an empty list for a quadratic with no roots. The [0.9.2 decoder](https://github.com/adobe/trustmark/blob/4a1a3ce97b3f81bb00b73bed4512038171508f87/python/trustmark/bchecc.py#L259-L283) returns that count directly. The [data layer](https://github.com/adobe/trustmark/blob/4a1a3ce97b3f81bb00b73bed4512038171508f87/python/trustmark/datalayer.py#L166-L209) treats only −1 as failure. This gives the same outward zero for a failed search and for a clean codeword.

The four independent false IDs removed by the corrected decoder all used BCH_3.

| Run | File | Type | Corrections | Distance | Failure |
| ---: | --- | --- | ---: | ---: | --- |
| 01 | `0681.png` | ASCII7 | 3/3 | 14 | Correction to a byte-alignment bit |
| 03 | `0769.jpg` | ASCII7 | 0/3 | 11 | Two roots required, none found |
| 06 | `0428.png` | ASCII7 | 0/3 | 8 | Two roots required, none found |
| 07 | `0132.jpg` | ASCII5 | 0/3 | 13 | Two roots required, none found |

[Adobe PR 47](https://github.com/adobe/trustmark/pull/47) adds three checks. The [BCH decoder](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/bchecc.py#L263-L291) requires the right number of roots within capacity and compares the corrected parity with freshly generated parity. The [data layer](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L187-L206) rejects changes to zero bits added for byte alignment. Those bits were never transmitted.

## Reproduce the comparison

Run from this report directory with Python 3.12, NumPy 2.3.5, Git and the two sibling experiment directories. The script imports the checkout's TrustMarkID codec. The measured classifier comes from [TrustMarkID d9c4152](https://github.com/pchemguy/TrustMarkID/tree/d9c41526d98019be062a3957abd2149dfa7f7a5e). Supply a trusted, complete Adobe Git clone with these commits.

| Input | Revision |
| --- | --- |
| PyPI 0.9.2 decoder sources | [4a1a3ce97b3f81bb00b73bed4512038171508f87](https://github.com/adobe/trustmark/tree/4a1a3ce97b3f81bb00b73bed4512038171508f87/python/trustmark) |
| Corrected decoder sources | [4c60b9fdb4125fca3001f0803e6890a6b55371ac](https://github.com/adobe/trustmark/tree/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark) |

```console
python replay.py ADOBE_CHECKOUT NEW_OUTPUT
```

Replace both arguments with actual paths. The script verifies each reading log hash, loads the two Adobe modules from each revision into a temporary directory, checks the baseline and compares the results. The new output directory contains `results.json` and `changes.csv`. Compare both files with [evidence](evidence/). No model weights, generated images or network access are needed with a complete clone. Treat bit strings as text when importing the CSV.
