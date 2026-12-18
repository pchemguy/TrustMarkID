# Protected scheme selector

**Verified.** The [identifier format](../../spec/PAYLOAD.md#framing) uses a protected copy of the two active TrustMark version bits and a two-bit type code. The selector must agree with the decoder that Adobe used. For type code `01`, the integer value occupies 36 bits under `BCH_SUPER` or 64 bits under `BCH_4`. All three text encodings fit every scheme subject to their character limits.

## Verification

| Scope | Evidence |
| --- | --- |
| T-055 and T-056 | [Codec review](7.1.md) covers all 64 prefix and scheme pairs, the two integer widths, end bits, padding and 384 single-bit correction trials. |
| T-057 and T-058 | [Command review](7.2.md) covers ordinary and measured readers, reopened copies, independently marked images and the installed candidate. |
| T-059 | [Phase review](PHASE-REPORT.md) covers all 389 tests, the active design and package readiness. |

The 64 pairs include 14 valid combinations, 48 unequal selectors and two schemes that cannot carry integers. The decoder distinguishes UInt36 and UInt64 even when both encode zero. The zero-filled frame is invalid because the `0000` prefix requires a nonempty ASCII5 field and an end bit.

## JPEG experiment

The [marked PNG](../../../../tmid/tests/fixtures/007.png) is a synthetic 512 × 512 RGB chart. Its ASCII6 payload for `007` is `24105C0000` under `BCH_SUPER`. Each JPEG export uses the PNG directly. The table uses Pillow's default chroma sampling. Raw errors count differences between the 100 thresholded decisions and Adobe's encoding of the known frame. The correction count describes the selected BCH decoder.

| Input | Raw errors | BCH corrections | Read |
| --- | ---: | ---: | --- |
| PNG | 1 | 1/8 | `007` |
| JPEG 75 | 1 | 1/8 | `007` |
| JPEG 50 | 2 | 2/8 | `007` |
| JPEG 30 | 1 | 1/8 | `007` |
| JPEG 20 | 9 | — | `not-detected` |
| JPEG 10 | 29 | — | `not-detected` |
| JPEG 5 | 43 | — | `not-detected` |

For each chroma setting, the sweep tests every integer quality from 1 through 30. These counts include the corresponding cases in the table above.

| Sampling | Correct ID | No detection | Incompatible | Incorrect ID |
| --- | ---: | ---: | ---: | ---: |
| 4:2:0 | 12 | 18 | 0 | 0 |
| 4:4:4 | 18 | 11 | 1 | 0 |
| 4:2:2 | 17 | 13 | 0 | 0 |
| Total | 47 | 42 | 1 | 0 |

At quality 6 with 4:4:4 sampling, 33 decisions differed from the known packet. Adobe selected `BCH_4` and reported 4/4 corrections. The detected selector was `10` and the recovered prefix began with `01`. The exact comparison failed. `check` reported `incompatible` and `read --stats` returned null identifier and encoding with exit 1.

## Environment and limits

Linux CPU, Python 3.12.16, Pillow 13.0.0, TrustMark 0.9.2 model P, strength 1.5, binary mode with ECC, and PyTorch 2.7.1. These observations apply to this chart and encoder. They do not predict a quality threshold or an error rate for other images. A recovered selector can coincide with an incorrect decoder choice. Windows and GPU execution are untested.

## TODO

None.
