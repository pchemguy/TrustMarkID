# TrustMarkID architecture

The four [commands](PROJECT.md#working-with-an-image) run in a single Python process. A dry run and a real embed share the same encoding plan. Checking, reading and verifying saved images share a single inspection operation.

## Responsibilities and dependencies

| Part | Responsibility | Depends on |
| --- | --- | --- |
| Command line | Parse arguments, select the operation and present its result or error. | Application operations |
| Application operations | Coordinate each command, interpret detection results and verify saved copies. | Identifier codec, image I/O and TrustMark adapter |
| Identifier codec | Normalize input, choose the type and error correction scheme, frame the payload and validate decoded bits. | Python standard library |
| Image I/O | Open images, create new destinations, close files and reopen saved copies. | Pillow and the filesystem |
| TrustMark adapter | Configure model P, translate scheme identifiers and invoke embedding, decoding and removal. | Adobe TrustMark and its model weights |

The application passes images in memory between image I/O and the TrustMark adapter. Only the adapter imports TrustMark. It does so on demand because [constructing a TrustMark instance loads models](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L125-L132). A command reuses its model instance for verification and loads the remover only for `remove`.

## One encoding decision

The codec applies the integer rules first. For text, it treats separator substitutions as provisional until the whole identifier fits ASCII5. For example, the digit in `acme-7` rules out ASCII5, so the codec retains the hyphen and stores `ACME-7` in ASCII6.

The codec counts the four-bit prefix, value and any end bit before padding. It selects the strongest scheme that fits from a single table of protected capacities shared by encoding and decoding. It rejects overflow before model initialization. The codec writes the selected scheme's two selector bits followed by the two-bit type code and the value field. The width of an unsigned integer follows from the scheme. BCH protects the [entire prefix](spec/PAYLOAD.md#framing). Adobe supplies the BCH bits and the four unprotected version bits.

- `embed --dry-run` reports the plan's normalized value, encoding, required bit count and scheme. It needs no output path or model weights.
- `embed` passes the plan's padded bits and scheme to the adapter. The adapter checks that the padded length matches the [configured capacity](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L135-L139) before encoding. This guards against [silent truncation](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L118-L125) if upstream capacities change.

The adapter keeps error correction enabled and uses binary mode for encoding and decoding. It passes the embedding strength directly as `WM_STRENGTH` (default `1.5`, overridden by `--strength`). [Model P applies its own scaling](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L465-L487).

## One inspection operation

The adapter returns the detection flag, detected scheme and binary payload. The application consults the flag first. When a watermark is detected, the codec uses the detected scheme to validate the binary payload length, agreement of both selector bits, type and field framing. It returns the stored value without applying input normalization again. This preserves significant leading zeros and case.

| Model result | Codec result | Inspection result |
| --- | --- | --- |
| No detection | Skipped | No model P watermark detected |
| Detected | Unknown scheme, unequal selectors, invalid integer width or malformed payload | Watermark detected without a usable identifier |
| Detected | Matching selectors and valid typed value | Compatible payload with its typed identifier |

`check` reports the classification. `read` can return an identifier only in the last case. Errors opening a file, loading a model or running inference interrupt inspection. They cannot produce a negative detection result.

### Optional inspection statistics

On `check --stats` or `read --stats` the adapter observes the scores before thresholding and the correction state from that same inference. For a positive result with a known scheme, a separate Adobe data layer regenerates the packet from the recovered binary payload. The adapter compares the 96 protected positions and reports the distance independently of the correction count. The active decoder stays intact. The application reuses its classifier and the CLI emits [the measured result](SPEC.md#read-statistics). A selector mismatch suppresses the ID and preserves the measurements of the detected scheme. Ordinary inspection and both writers bypass measurement. Only the adapter depends on Adobe's internal decoder structure.

### Dependency and experiment records

The [build definition](../../pyproject.toml) pins Adobe’s Python subdirectory by Git commit. The [experiment recorder](../../tools/README.md#recording-the-installed-trustmark-revision) reads the installed distribution metadata separately from the CLI. It records the resolved commit even for experiments that request a moving branch.

## Saved copies

Image I/O opens the source read-only and creates the destination exclusively. If another process creates the destination during inference, the write fails without replacing that file. Image I/O closes the saved copy and reopens it for inspection. This extra read checks the effect of image compression on the watermark.

- `embed` succeeds only if inspection recovers the planned type and stored value. Comparing just the printed identifier could miss a change of type.
- `remove` uses the model P remover and reports whether inspection still detects a watermark. An unsupported or malformed payload still counts as a detection.

Exclusive creation prevents overwrites. A destination can exist before verification finishes, so callers must use the command result to determine success.
