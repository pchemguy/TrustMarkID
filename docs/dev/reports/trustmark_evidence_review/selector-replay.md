# Replaying selector errors

[Review](README.md) · [Machine-readable observations and counts](evidence.json) · [Source records](https://github.com/Original-Pictures/soft-bindings-benchmark/tree/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/results-gpu/image)

This supplement separates the published image observations from two new packet experiments. The first reconstructs possible decoding errors consistent with the observations. The second changes only the scheme selector in known TrustMarkID packets. Both operate after the image decoder has made 100 binary decisions. Neither measures the probability of a bit changing in an image.

## One bit, two valid IDs

Start with the ordinary encoding of UInt36 `742` in TrustMarkID 0.7.0. Change only position 98, counting from zero. Adobe now reads selector `10`, interprets 68 data bits and 28 parity bits, and returns a corrected payload. Its protected prefix `1001` declares `BCH_4` and an unsigned integer. The result passes [the TrustMarkID reader](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/src/tmid/codec.py#L145-L156) as UInt64 `199352767977`.

| Positions changed | Selector | Adobe result | TrustMarkID result |
| --- | --- | --- | --- |
| None | `00` | 40 bits, present | UInt36 `742` |
| 99 | `01` | Rejected | No detection |
| 98 | `10` | 68 bits, present | UInt64 `199352767977` |
| 98 and 99 | `11` | Rejected | No detection |

These are the two unaltered encodings, grouped as 96 bits followed by the four version bits. Remove the space before decoding.

```text
000100000000000000000000000000101110011010100101001110010101111010010010111010011111010110101101 0000
100100000000000000000000000000101110011010100101100111010101111010010010111010011111010110101101 0010
```

The two valid encodings differ at positions **0, 48, 50, 53 and 98**. The altered first packet already has the second packet's selector. Only four differences remain inside positions 0–95, exactly the correction capacity of `BCH_4`. Correcting bit 0 changes the protected copy of the selector. The consistency check therefore succeeds under the wrong scheme. The reverse substitution also works. The two schemes define separate codes, each with its own correction guarantee.

### Controlled substitutions

I used [TrustMarkID at `d9c4152`](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/src/tmid/codec.py) and two versions of Adobe's Python data layer. The [benchmark revision](https://github.com/adobe/trustmark/blob/2ecb73ad28d1a3f66ac9dc19e1b667711f14314f/python/trustmark/datalayer.py) precedes the [November 2026 validation change](https://github.com/adobe/trustmark/commit/d513671a8f22d89fd943ce39da6baff787a5ac45). The [later revision](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py) includes it. The same example above succeeds on both.

For every `i` from 0 to 1,023, the inputs were decimal `i`, `ID` followed by six decimal digits for `i`, decimal `2**36 + i` and `EXAMPLE` followed by four decimal digits for `i`. Each family selects a different scheme. I verified all 4,096 unchanged controls and tested each of the three alternative selectors while keeping bits 0–97 intact.

| Adobe revision | Altered packets | Adobe rejected | Adobe accepted wrong data | Of those, wrapper rejected | Different ID accepted | Original ID returned |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `2ecb73a` | 12,288 | 12,004 | 284 | 283 | 1 | 0 |
| `4c60b9f` | 12,288 | 12,063 | 225 | 224 | 1 | 0 |

In the later revision, 158 of the 8,192 single-bit substitutions and 67 of the 4,096 two-bit substitutions passed Adobe's decoder. TrustMarkID rejected 222 due to a selector mismatch and two due to invalid fields. The sole compatible substitution was the single-bit case above. The selected inputs and equal numbers per scheme are artificial. These proportions do not estimate real-world error rates.

## What the benchmark makes observable

[Kazempourradi et al.](https://arxiv.org/html/2610.04151v1) released [model P files for strengths 0.8, 1 and 1.5](https://github.com/Original-Pictures/soft-bindings-benchmark/tree/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/results-gpu/image). In the [adapter](https://github.com/Original-Pictures/soft-bindings-benchmark/blob/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/scripts/models_image.py#L79-L106), each trial uses `BCH_5`, binary mode and a 61-bit payload. The decoder thresholds the model output and passes those same raw bits to the BCH data layer. The adapter discards the scheme. The [scoring code](https://github.com/Original-Pictures/soft-bindings-benchmark/blob/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/scripts/bench_image.py#L99-L114) records three quantities relevant here.

| Field | Meaning |
| --- | --- |
| `matches` | Number of the 100 bits equal to the transmitted word before error correction |
| `native_detect` | The data layer accepted a payload |
| `payload_exact` | The data layer accepted and returned the exact 61-bit original |

The benchmark does not release the raw received word or decoded string for each trial. I used the [fixed seed and generator](https://github.com/Original-Pictures/soft-bindings-benchmark/blob/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/scripts/common.py#L28-L45), the [zero-based item index and salt](https://github.com/Original-Pictures/soft-bindings-benchmark/blob/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/scripts/bench_image.py#L50-L86) and the [locked Adobe revision](https://github.com/Original-Pictures/soft-bindings-benchmark/blob/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/scripts/sources.lock.json) to regenerate the transmitted word. For each selected record I tested every set of exactly `100 - matches` distinct flipped positions and retained the selectors consistent with **both** observed flags.

The [JSON file](evidence.json) contains the reconstructed data, expected word, observed fields and outcome counts by selector. The 12 records comprise all ten one-error observations that failed exact recovery plus both accepted wrong decodes with at least 95 matching bits. The selection excludes simple rejections with two or more errors. It is designed to diagnose these cases, not estimate the incidence of selector corruption.

### Single-error rejections

Every flip at positions 0–97 produced exact recovery for each of the ten observations. Positions 96 and 97 are ignored. In the other 96 cases BCH corrected the error. Each row below had 99 matches, a negative detection and a negative exact-match flag.

| Strength | Record | Source | Transformations | Possible received selector |
| ---: | ---: | --- | --- | --- |
| 0.8 | 26 | `ales-krivec-15949.png` | JPEG 90 | `00` or `11` |
| 0.8 | 35 | `davide-ragusa-716.png` | WebP 80 | `00` or `11` |
| 0.8 | 41 | `jeremy-cai-1174.png` | Crop 90%, JPEG 60, 75 and 90 | `00` in each of four trials |
| 0.8 | 45 | `martin-wessely-211.png` | Crop 90% | `00` or `11` |
| 1.0 | 63 | `0804.png` | Brightness ×1.2 | `00` or `11` |
| 1.5 | 35 | `davide-ragusa-716.png` | JPEG 60 | `00` or `11` |
| 1.5 | 63 | `0804.png` | Brightness ×1.2 | `00` or `11` |

Record 41 provides a useful distinction. Changing `01` to `11` yielded an accepted wrong payload in replay, inconsistent with the observed rejection. Changing `01` to `00` reproduced rejection. Under this reconstruction, bit 99 was therefore the only possible error in each of those four trials. They share the same image and message.

### Accepted wrong payloads

The two Kodak records were positive while returning incorrect data. Their recorded Hamming distances were three and four. The counts below partition all possible error placements at the recorded distance. Only the last two columns match both observed flags.

| Source and condition | All placements | Exact A with `01` | Rejected | Wrong with `11` | Wrong with `10` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `kodim20.png`, index 19, strength 0.8, JPEG 75 | 161,700 | 152,096 | 9,231 | 373 | 0 |
| `kodim24.png`, index 23, strength 1.5, JPEG 60 | 3,921,225 | 3,612,280 | 296,819 | 12,041 | 85 |

Every admissible wrong decode requires a selector change. As a cross-check, the exact counts equal the number of ways to place the errors among the first 98 positions, choosing three or four respectively. Restoring the correct selector puts all these examples within `BCH_5` capacity. Replaying a known selector diagnoses a failure. A blind reader has no such reference, and the number of possible masks does not determine how likely a neural decoder is to make any given error.

## Reproducing the packet checks

The analysis used Python 3.12.16 and NumPy 2.3.5. The released benchmark [environment lock](https://github.com/Original-Pictures/soft-bindings-benchmark/blob/6158ae83b55e3353217e4562ddaf7ff56da1e9b5/watermarking/bench-2026-09/results-gpu/locks/requirements-gpu-main.lock) used NumPy 2.4.6. I regenerated the 12 selected inputs with NumPy 2.4.6 as a separate check. Every 61-bit input and every 100-bit expected word matched the supplied results. To check generation independently, compare them with `payload(100, index, salt="100")[:61]` from the benchmark using seed `20260923`. All inferences about the particular selectors are conditional on this reconstruction and the locked decoder.

For an isolated check, put the following files together in an empty working directory. The two Adobe modules use a package-relative import, so preserve each subdirectory. The examples below only read files and work on arrays in memory. No model weights or images are needed.

| Path | Source |
| --- | --- |
| `evidence.json` | [This report's results](evidence.json) |
| `codec.py` | [TrustMarkID codec](https://github.com/pchemguy/TrustMarkID/blob/d9c41526d98019be062a3957abd2149dfa7f7a5e/tmid/src/tmid/codec.py) |
| `locked/datalayer.py` and `locked/bchecc.py` | Benchmark [data layer](https://github.com/adobe/trustmark/blob/2ecb73ad28d1a3f66ac9dc19e1b667711f14314f/python/trustmark/datalayer.py) and [BCH implementation](https://github.com/adobe/trustmark/blob/2ecb73ad28d1a3f66ac9dc19e1b667711f14314f/python/trustmark/bchecc.py) |
| `later/datalayer.py` and `later/bchecc.py` | Later [data layer](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py) and [BCH implementation](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/bchecc.py) |

### Checking the ID substitution

The example prints both accepted values for each revision. Run the Python blocks without optimization so that assertions execute.

```python
from codec import Scheme, plan, unpack
from locked.datalayer import DataLayer as Locked
from later.datalayer import DataLayer as Later

for layer in (Locked, Later):
    decoder = layer(100, False, 0)
    raw = decoder.encode_binary([plan("742").bits])
    for bit, expected in [(0, "742"), (1, "199352767977")]:
        raw[0, 98] = bit
        bits, present, scheme = decoder.decode_bitstream(raw, MODE="binary")[0]
        assert present and scheme == 2 * bit
        actual = unpack(bits, list(Scheme)[scheme])
        assert actual == plan(expected).identifier
        print(actual.kind.name, actual.value)
```

### Checking all twelve records

This block recomputes the full breakdown, including all 3,921,225 four-error placements. It takes substantially longer than the two-packet check. Each printed line identifies a record whose complete counts agree with the JSON file.

```python
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

from locked.datalayer import DataLayer

evidence = json.loads(Path("evidence.json").read_text(encoding="utf-8"))
decoder = DataLayer(100, False, 1)
for record in evidence["selected_records"]:
    data = record["reconstructed_61_bits"]
    raw = decoder.encode_binary([data]).astype(bool)
    assert "".join(str(int(b)) for b in raw[0]) == record["reconstructed_100_bits"]
    counts = Counter()
    for indices in combinations(range(100), 100 - record["observed"]["matches"]):
        trial = raw.copy()
        for i in indices:
            trial[0, i] = not trial[0, i]
        got, valid, scheme = decoder.decode_bitstream(trial, MODE="binary")[0]
        outcome = "rejected" if not valid else "exact" if got == data else "wrong"
        counts[f"{scheme:02b}", outcome] += 1
    expected = {(r["selector"], r["outcome"]): r["masks"]
                for r in record["enumerated_counts"]}
    assert counts == expected and sum(counts.values()) == record["all_masks"]
    print(record["item"], record["strength"], record["transform"])
```

### Checking all selector substitutions

This final example rebuilds the structured corpus. It checks every intact control and every cell of the transition counts in the accompanying data. It prints one summary for each decoder revision.

```python
import json
from collections import Counter, defaultdict
from pathlib import Path

from codec import PayloadError, Scheme, plan, unpack
from locked.datalayer import DataLayer as Locked
from later.datalayer import DataLayer as Later

results = json.loads(Path("evidence.json").read_text(encoding="utf-8"))
schemes = list(Scheme)
for name, layer in [("benchmark_adobe", Locked), ("later_adobe", Later)]:
    layers = [layer(100, False, v) for v in range(4)]
    counts = defaultdict(Counter)
    for i in range(1024):
        inputs = [str(i), f"ID{i:06d}", str(2**36 + i), f"EXAMPLE{i:04d}"]
        for src, text in enumerate(inputs):
            entry = plan(text)
            assert entry.scheme == schemes[src]
            raw = layers[src].encode_binary([entry.bits])
            decode = layers[1].decode_bitstream
            assert decode(raw, MODE="binary")[0] == (entry.bits, True, src)
            for dst in range(4):
                if dst == src:
                    continue
                trial = raw.copy()
                trial[0, 98:] = [dst // 2, dst % 2]
                bits, present, selected = decode(trial, MODE="binary")[0]
                assert selected == dst
                outcome = "adobe_rejected"
                if present:
                    assert bits != entry.bits
                    try:
                        actual = unpack(bits, schemes[selected])
                    except PayloadError:
                        outcome = "trustmarkid_rejected"
                    else:
                        assert actual != entry.identifier
                        outcome = "other_identifier"
                counts[f"{src:02b} to {dst:02b}"][outcome] += 1
    expected = results["selector_substitutions"]["counts"][name]
    assert counts == expected["mutations_by_selector"]
    print(name, sum(counts.values(), Counter()))
```
