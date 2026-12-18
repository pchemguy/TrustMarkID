# TrustMarkID specification

People distributing images use `tmid` to mark a copy with a short identifier, check for a watermark, read its stored value or attempt removal. All four commands use Adobe TrustMark model `P`. A compatible payload establishes only that the decoded bits satisfy this format. It gives no assurance of authorship, image authenticity or recovery after further processing. A negative result means that model P did not detect a watermark in the image inspected.

The [project brief](PROJECT.md) defines the use cases. The [command line and application](DECOMPOSITION.md#command-line-and-application-operations) coordinate the [codec, image I/O and model adapter](ARCHITECTURE.md#responsibilities-and-dependencies) in one Python process. The CLI is public. [DECOMPOSITION](DECOMPOSITION.md) owns the internal Python signatures and types. The [identifier format](spec/PAYLOAD.md) defines normalization, bit layout, capacity selection, frame validation and the reference examples.

## Invocation

```text
tmid check IMAGE
tmid read IMAGE
tmid embed [OPTIONS] IMAGE ID -o OUTPUT
tmid embed --dry-run [OPTIONS] IMAGE ID [-o OUTPUT]
tmid remove IMAGE -o OUTPUT
```

`IMAGE` and `OUTPUT` are filesystem paths. Pass `ID` as a single argument, retaining leading zeros. Options follow the command and can precede or follow its positional arguments. Use `--` to end option parsing, for example `tmid embed -o copy.png -- input.png -7`. `-h` or `--help` at the top level or for a command prints usage and exits with status 0 without processing an image.

| Embed option | Effect |
| --- | --- |
| `--case-sensitive` | Preserve ASCII letter case. |
| `--keep-spaces` | Protect internal spaces from substitution. |
| `--keep-dashes` | Protect hyphens from substitution. |
| `--strength NUMBER` | Pass a finite positive number to the encoder. The default is `1.5`. |

Reject missing or extra arguments, unknown options, options on the wrong command and invalid strength values, including zero, infinities and NaN. For both forms of `embed`, validate the command and build one [encoding plan](spec/PAYLOAD.md#choosing-the-stored-identifier) before image I/O or model loading.

A dry run requires the `IMAGE` argument but ignores both paths. Neither path needs to exist. It performs no image access, TrustMark import, weight download or inference.

## Command results

Reserve standard output for the result. Each nonempty result in the table is one newline-terminated line. A dash means an empty stream. Suppress progress and model chatter. On a processing failure, include the relevant cause in the diagnostic on standard error.

| Command and outcome | Standard output | Standard error | Exit |
| --- | --- | --- | ---: |
| `check`, inspection completed | `not-detected`, `incompatible` or `compatible` | — | 0 |
| `read`, compatible | Stored identifier | — | 0 |
| `read`, no usable identifier | — | `not-detected` or `incompatible` | 1 |
| `embed --dry-run`, plan fits | JSON plan | — | 0 |
| `embed`, saved type and value match | `verified` | — | 0 |
| `embed`, verification fails | — | Verification diagnostic | 1 |
| `remove`, no detection in saved copy | `not-detected` | — | 0 |
| `remove`, any detection in saved copy | `detected` | — | 1 |
| Invalid invocation or `IdentifierError` | — | Input diagnostic | 2 |
| `ImageError` or `ModelError`, including on readback | — | Processing diagnostic | 3 |

`read` prints integers in unsigned decimal and text in its stored case. To keep one line and avoid emitting control characters, render backslash as `\\` and bytes `0x00`–`0x1F` and `0x7F` as `\xHH` with uppercase hexadecimal digits. Leave other characters unchanged. A process argument cannot contain NUL, but a decoded ASCII7 value can.

A dry run returns a JSON object. Use a string for `identifier` even for integers so consumers can preserve all 64 bits. `encoding` and `scheme` use the exact names in the [format tables](spec/PAYLOAD.md#framing). `required_bits` is the integer count before right padding. Field order and JSON whitespace within the line are immaterial. This is the result for `tmid embed --dry-run missing.png acme-7`.

```json
{"identifier":"ACME-7","encoding":"ASCII6","required_bits":40,"scheme":"BCH_SUPER"}
```

Diagnostics identify the failed argument or operation and explain the cause. Report excess length in bits. For save, readback and verification failures, identify the output path and whether the command created it. Never report successful verification or a detection outcome when inspection failed.

## Model boundary

Only the [adapter](DECOMPOSITION.md#image-io-and-model-adapter) imports TrustMark, on demand. For an image command, create one instance with `model_type="P"` and `use_ECC=True`. Set `loadRemover=True` for `remove` and `False` otherwise. Model initialization may fetch weights. Report initialization failures, [missing required models](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L125-L161) and inference failures as `ModelError`.

- For `embed`, use the plan's scheme as `encoding_type`. Before encoding require `len(plan.bits)`, the [protected capacity](spec/PAYLOAD.md#framing) and `schemaCapacity()` to agree. A mismatch is a `ModelError`. Adobe can [truncate or pad binary input](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L118-L125). Send the exact bits to `encode` with `MODE="binary"` and the unchanged strength as `WM_STRENGTH`. [Model P applies its own scaling](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L465-L487).
- For every inspection, call `decode` with `MODE="binary"`. Require the [result tuple](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L443-L458) with a payload string, Boolean detection flag and version. A missing field or invalid result type is a `ModelError`. Map the returned version to the scheme, even on the instance that encoded the image. Pass unknown versions and malformed bit strings to [inspection](#inspection) for classification.
- For `remove`, call [`remove_watermark`](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L510-L527) with its own default strength. Removal requires no successful read of the source identifier.

## Inspection

`check` and `read` inspect the source. The writing commands inspect the reopened destination with the same model instance used for the transformation. Apply the [shared inspection rules](DECOMPOSITION.md#inspection-and-verification) in order.

| Observation | Result | Consequence |
| --- | --- | --- |
| Detection flag false | `not-detected` | Ignore the bits and version. |
| Detection flag true and version unknown | `incompatible` | No scheme can be assumed. |
| Detection flag true and known version, but [frame validation](spec/PAYLOAD.md#reading-a-frame) raises `PayloadError` | `incompatible` | The watermark counts as detected. |
| Detection flag true and valid frame | `compatible` | Return the decoded kind and stored value. |

A compatible result retains its type even when two identifiers print identically. `embed` succeeds exactly when the recovered kind and value both match the plan. On failure, `VerificationError` identifies no detection, an incompatible frame or a mismatched identifier. `remove` reports any surviving detection, including an incompatible one. Neither command retries with another scheme, strength or model.

## Image files

Use single-frame PNG or JPEG input, identified by content. Require an opaque image that Pillow can convert to RGB. Reject images with transparent or partially transparent pixels, multiple frames, unsupported formats or unreadable data as `ImageError`. Apply EXIF orientation once when loading, then work in RGB. Save an RGB copy at the oriented dimensions. Select PNG for `.png` and JPEG for `.jpg` or `.jpeg`, ignoring suffix case. Reject other output suffixes as `ImageError`. Do not copy source metadata such as EXIF into the output.

[Image I/O](DECOMPOSITION.md#image-io-and-model-adapter) loads the source read-only and closes the input file. The adapter borrows the loaded image and returns a new image for either transformation. The application closes all images it receives on every exit path. File and image failures, including write, close and reopen failures, propagate as `ImageError`.

Create `OUTPUT` exclusively and write through that handle. An existing path, including an alias of the source or a file created during inference, causes `ImageError` without replacement. Close the writer before reopening the saved bytes for inspection. Leave the source untouched.

A file may become visible before verification. If a write or close fails after creation, leave the potentially incomplete file in place and warn that it may be incomplete. Keep completed files after a failed readback, verification mismatch or surviving detection. The exit status tells callers whether they obtained the requested result. A retry needs a free destination.

## Acceptance

The [identifier examples and fixed frames](spec/PAYLOAD.md#acceptance-examples) apply to the plan and decoder. The following cases exercise their use across commands.

| Case | Required observation |
| --- | --- |
| Plan without an image or installed weights | The example dry run succeeds. Supplying `-o` leaves even an existing file untouched. `012345678901` fails with status 2 and reports 76 required bits against 75. |
| Embed and read a marked copy | With `acme-co`, the adapter receives 40 bits and strength `1.5`. On successful verification, `check` reports `compatible` and `read` prints `ACME_CO`. With `--keep-dashes --strength 0.8` the corresponding values are 61 bits, `0.8` and `ACME-CO`. |
| Decoder reports no mark, a reserved tag or a valid identifier | `check` distinguishes the three results. Only the last yields an identifier on `read`. A false flag takes precedence even over valid-looking bits. |
| Read a payload with a control character | The ASCII7 frame ending in NUL in the [fixed frames](spec/PAYLOAD.md#fixed-frames) prints `A\x00`. The five literal characters `A\x00` would print `A\\x00`. |
| Saved payload differs from the in-memory result | A saved ASCII6 string `7` fails verification against UInt36 `7`. A different number, a malformed frame and no detection also fail. A readback I/O or inference error exits 3. |
| Remove from a copy | A surviving reserved tag yields `detected` and status 1. A negative flag yields `not-detected` and status 0. Both results describe the reopened copy. |
| Model capacity differs or weights are unavailable | Report a processing failure before encoding or creating an output. |
| Input orientation and transparency | A 600 × 400 JPEG with a 90° EXIF rotation produces a 400 × 600 copy without a second rotation. A PNG with a transparent pixel fails with status 3 before output creation. |
| Destination collision or failed write | Preserve source and pre-existing destination bytes. A newly created partial file receives the incomplete-file diagnostic. No failure prints `verified`. |
