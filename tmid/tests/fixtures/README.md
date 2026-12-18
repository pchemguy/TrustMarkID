# Compatibility samples

`integers.json` contains complete protected frames in hexadecimal, scheme name, declared kind and expected integer. Preserve all four bits of every hexadecimal digit.

[adobe42.png](adobe42.png) is a synthetic 512 × 512 RGB chart from `test_live.cover`. Adobe TrustMark 0.9.2 on CPU encoded `100000002A` (expanded to 40 binary digits) directly with model P, `BCH_SUPER` and strength 1.5. `tmid read` must return `42` as UInt36. The wrapper encoder did not create this file.
