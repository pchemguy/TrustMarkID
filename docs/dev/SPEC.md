# TrustMarkID specification

People distributing images use `tmid` to mark a copy with a short identifier, check for a watermark, read its stored value or attempt removal. All four commands use Adobe TrustMark model `P`. A compatible payload establishes only that the decoded bits satisfy this format. It gives no assurance of authorship, image authenticity or recovery after further processing. A negative result means that model P did not detect a watermark in the image inspected.

The [project brief](PROJECT.md) defines the use cases. The [command line and application](DECOMPOSITION.md#command-line-and-application-operations) coordinate the [codec, image I/O and model adapter](ARCHITECTURE.md#responsibilities-and-dependencies) in one Python process. The CLI is public. [DECOMPOSITION](DECOMPOSITION.md) owns the internal Python signatures and types. The [identifier format](spec/PAYLOAD.md) defines normalization, bit layout, capacity selection, frame validation and the reference examples.

## Invocation

```text
tmid check [--stats] IMAGE
tmid read [--stats] IMAGE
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

The following table covers ordinary output. The [statistics option](#read-statistics) changes the result format for completed checks and reads, including reads without a usable ID.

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

## Read statistics

`tmid check --stats IMAGE` and `tmid read --stats IMAGE` accept the option before or after the image. The option belongs only to these commands. Without it, the [ordinary results](#command-results) apply.

For each completed inspection, print one newline-terminated JSON object on standard output and leave standard error empty. Include `status`, `scheme` and `stats`. Only `read` adds `identifier` and `encoding`. A compatible ID is a JSON string in its stored form, including unsigned decimal integers. JSON handles escaping directly. Use the exact [kind and scheme names](spec/PAYLOAD.md#framing). On an unusable read both ID fields are null.

| Status | Scheme | BCH fields | Check exit | Read exit |
| --- | --- | --- | ---: | ---: |
| `compatible` | Detected name | Measured | 0 | 0 |
| `incompatible`, known scheme | Detected name | Measured | 0 | 1 |
| `incompatible`, unknown scheme | null | null | 0 | 1 |
| `not-detected` | null | null | 0 | 1 |

An invalid invocation returns 2. Processing failures return 3. Both leave stdout empty and print a diagnostic on stderr. If a required measurement cannot be obtained reliably, fail the statistics request as a model error. Never replace a failed measurement with zero.

### Statistics fields

The `stats` object always contains exactly these seven keys. Use finite JSON numbers when available. The three signal measurements use the magnitudes of the single model P inference's 100 pre-threshold scores. They are model-specific diagnostics and have no probability interpretation.

| Key | Definition |
| --- | --- |
| `mean_abs_logit` | Arithmetic mean of the 100 magnitudes. |
| `p10_abs_logit` | Linear tenth percentile. Sort ascending and interpolate at zero-based index 9.9, 90% of the way from the tenth to the eleventh value. |
| `schema_min_abs_logit` | Minimum magnitude of the final two scores. Adobe uses those two bits to select the scheme. |
| `corrected_bits` | BCH corrections in the 96 payload and ECC bits, including any correction to the prefix. Exclude the four version bits. |
| `correction_capacity` | Integer correction limit in bits for the detected scheme. BCH_SUPER allows 8, BCH_5 allows 5, BCH_4 allows 4 and BCH_3 allows 3. |
| `ecc_utilization` | `corrected_bits / correction_capacity` as a fraction from 0 through 1. |
| `reencoding_distance` | Integer Hamming distance from 0 through 96 between the observed protected bits and the codeword for the recovered binary payload under the detected scheme. |

The BCH fields are the final four rows. Report them for a successful BCH decode with a known scheme even when the protected selector disagrees with that scheme or the frame is otherwise invalid. A negative flag takes precedence over any apparent payload or decoder state. Version errors can select the wrong scheme. These counts describe the decoder's actions and cannot reveal every error relative to an unknown original.

To measure distance, map each captured score to 1 if strictly positive and 0 otherwise. Use the entire recovered bit string, including the protected selector, type, identifier, end bit and padding where applicable. Re-encode it once with [Adobe’s binary data layer](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/datalayer.py#L107-L148) under the detected scheme. Count disagreements in the first 96 positions. Exclude all four version bits. There is no second inference, image embedding or identifier normalization.

A distance different from `corrected_bits` indicates an inconsistency. Report both values independently. Do not clip the distance to capacity or change the classification. A distance of zero establishes codeword agreement only. A malformed recovered binary string or invalid reference packet on a known positive prevents a required measurement and gives exit 3. A well-sized binary payload with invalid TrustMarkID framing still supplies a distance.

A valid output for `read --stats` with illustrative scores is

```json
{"status":"compatible","scheme":"BCH_SUPER","identifier":"007","encoding":"ASCII6","stats":{"mean_abs_logit":7.1,"p10_abs_logit":2.3,"schema_min_abs_logit":7.4,"corrected_bits":3,"correction_capacity":8,"ecc_utilization":0.375,"reencoding_distance":3}}
```

For acceptance, magnitudes 0 through 99 in order must give 49.5, 9.9 and 98. Verify zero, nonzero and maximum distance, ignored version bits, disagreement with the correction count, zero and full utilization, corrections to payload and BCH bits, all four schemes, incompatible and negative detections, and one decode per request. Reject missing or repeated score captures, nonfinite values, unexpected shapes and inconsistent correction state. Remove the hook even on failure. Check unflagged reads and both writers without that hook.

## Model boundary

Install `trustmark @ git+https://github.com/adobe/trustmark.git@4c60b9fdb4125fca3001f0803e6890a6b55371ac#subdirectory=python` through [project metadata](../../pyproject.toml). This revision includes [BCH validation](https://github.com/adobe/trustmark/commit/d513671a8f22d89fd943ce39da6baff787a5ac45) for missing error locations and corrections to untransmitted padding. Verify rejection of the [captured invalid packets](reports/synthetic_false_positives/2026-12-19-03-bch-validation/README.md) and recovery of valid controls under each scheme.

For each TrustMark experiment, [record the installed source](../../tools/README.md#recording-the-installed-trustmark-revision). The development tool writes `version`, `commit_id` and `requested_revision` to a new JSON file before any optional Python script starts. Require the Adobe Git origin, Python subdirectory and complete resolved SHA even when the requested revision is `main`. Exclude URLs and arguments. On unverifiable metadata or file failure stop before launch. Use the same interpreter, preserve the record and return the script’s exit status.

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

For a known positive detection, compare the first two payload bits with the two version bits selecting the detected scheme, in the same order. On disagreement, report `incompatible` and withhold the identifier. This applies to ordinary and measured commands and to inspection of saved copies. Never infer a different scheme from the prefix.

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
| Inspect with `--stats` | Apply the [measurement checks](#statistics-fields). Verify all [outcome rows](#read-statistics), including a known incompatible frame and a negative result. |
| Plan without an image or installed weights | The example dry run succeeds. Supplying `-o` leaves even an existing file untouched. `012345678901` fails with status 2 and reports 76 required bits against 75. |
| Embed and read a marked copy | With `acme-co`, the adapter receives 40 bits and strength `1.5`. On successful verification, `check` reports `compatible` and `read` prints `ACME_CO`. With `--keep-dashes --strength 0.8` the corresponding values are 61 bits, `0.8` and `ACME-CO`. |
| Decode code `01` with matching selector | Accept UInt36 under `BCH_SUPER` and UInt64 under `BCH_4`. Report `incompatible` for `BCH_5` or `BCH_3`. Preserve the declared width even for zero. |
| Decoder reports no mark, an invalid type and scheme combination or a valid identifier | `check` distinguishes the three results. Only the last yields an identifier on `read`. A false flag takes precedence even over valid-looking bits. |
| Read a payload with a control character | The ASCII7 frame ending in NUL in the [fixed frames](spec/PAYLOAD.md#fixed-frames) prints `A\x00`. The five literal characters `A\x00` would print `A\\x00`. |
| Saved payload differs from the in-memory result | A saved ASCII6 string `7` fails verification against UInt36 `7`. A different number, a malformed frame and no detection also fail. A readback I/O or inference error exits 3. |
| Adobe recovers `BCH_4` with prefix `0110` | Both selector bits disagree. Report `incompatible`. Measured inspection includes `BCH_4` and its statistics. Only `read --stats` includes null identifier and encoding fields. Saved-copy verification fails for `embed` and reports `detected` for `remove`. Both keep the file and exit 1. |
| Remove from a copy | A surviving mark with an invalid type and scheme combination yields `detected` and status 1. A negative flag yields `not-detected` and status 0. Both results describe the reopened copy. |
| Model capacity differs or weights are unavailable | Report a processing failure before encoding or creating an output. |
| Input orientation and transparency | A 600 × 400 JPEG with a 90° EXIF rotation produces a 400 × 600 copy without a second rotation. A PNG with a transparent pixel fails with status 3 before output creation. |
| Destination collision or failed write | Preserve source and pre-existing destination bytes. A newly created partial file receives the incomplete-file diagnostic. No failure prints `verified`. |
