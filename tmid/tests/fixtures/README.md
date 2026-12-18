# Payload fixtures

`integers.json` contains complete protected frames in hexadecimal, scheme name, declared kind and expected integer. Preserve all four bits of every hexadecimal digit. The [framing rules](../../../docs/dev/spec/PAYLOAD.md#framing) define the prefix.

The images use the 512 × 512 RGB chart in `test_live.cover`, Adobe TrustMark 0.9.2 model P, binary mode with ECC, and strength 1.5 on CPU.

| Fixture | Scheme | Expected result |
| --- | --- | --- |
| [adobe42.png](adobe42.png) | BCH_SUPER | Adobe's encoder takes the 40 bits of `100000002A` directly. Read UInt36 `42`. |
| [68719476735.png](68719476735.png) | BCH_SUPER | Read the largest UInt36, `68719476735`. |
| [parity-mismatch.png](parity-mismatch.png) | BCH_4 | Adobe recovers `20000001000000000` in hex. Its protected selector `00` disagrees with the detected `10`. Expect `incompatible` and no ID. |
| [007.png](007.png) and [007.jpg](007.jpg) | BCH_SUPER | The protected frame is `24105C0000`. Read ASCII6 `007` with both leading zeros. The JPEG uses quality 95 and full chroma resolution. Both files serve as removal inputs. |

`test_integer_copies` embeds the boundary integers into fresh charts and checks their complete payloads through Adobe's decoder. The valid UInt64 frame for `68719476736` is `90000001000000000`.
