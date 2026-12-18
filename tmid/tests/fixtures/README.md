# Compatibility samples

`integers.json` contains complete protected frames in hexadecimal, scheme name, declared kind and expected integer. Preserve all four bits of every hexadecimal digit.

[adobe42.png](adobe42.png) is a synthetic 512 × 512 RGB chart from `test_live.cover`. Adobe TrustMark 0.9.2 on CPU encoded `100000002A` (expanded to 40 binary digits) directly with model P, `BCH_SUPER` and strength 1.5. `tmid read` must return `42` as UInt36. The wrapper encoder did not create this file.

[68719476735.png](68719476735.png) and [68719476736.png](68719476736.png) use the same chart. The phase 1 `tmid embed` command produced both copies with strength 1.5. Expect the filename stem as the unsigned value, respectively UInt36 with BCH_SUPER and UInt64 with BCH_4. Both were read successfully by a freshly installed command.

[007.png](007.png) is a phase 2 copy of the same synthetic chart made by `tmid embed input.png 007 -o marked.png` on CPU with TrustMark 0.9.2 model P at strength 1.5. Its ASCII6 frame uses BCH_SUPER. Reading it must preserve both leading zeros.

[007.jpg](007.jpg) uses the same 512 × 512 RGB source chart, identifier, model, scheme and strength as [007.png](007.png). The phase 3 installed CLI wrote it directly from the clean PNG at JPEG quality 95 with full chroma resolution. Expect a compatible ASCII6 `007`. The two formats provide marked inputs for independent removal checks.
