# TrustMarkID

TrustMarkID lets people who distribute images mark each copy with a short identifier and read it back later. It wraps [Adobe TrustMark](https://github.com/adobe/trustmark) in Python. Its primary interface is the `tmid` command line, which selects an encoding and the strongest error correction that fits the identifier.

## Working with an image

| Command | Result |
| --- | --- |
| `check [--stats] IMAGE` | Report whether model P detects no watermark, a compatible TrustMarkID payload, or a watermark with an unsupported or malformed payload. |
| `read [--stats] IMAGE` | Return the stored identifier for a compatible payload. Otherwise report the detection outcome without guessing an identifier. |
| `embed IMAGE ID -o OUTPUT` | Save a marked copy. Reopen it and verify both the selected data type and the normalized identifier before reporting success. |
| `remove IMAGE -o OUTPUT` | Attempt removal on a copy. Reopen the saved file and report whether a model P watermark is still detectable. |

Use `--stats` with `check` or `read` to compare the model's bit decisions and error correction across copies. Both commands report a single JSON record with the classification and [seven measurements](SPEC.md#statistics-fields), including the distance between the observed protected bits and the codeword for the recovered payload. Only `read` can return the ID. These measurements cannot establish that a recovered ID is correct.

Use [the tested Adobe revision](SPEC.md#model-boundary) for every image operation. Record the installed Git commit with each TrustMark experiment so results can be reproduced even when package versions coincide.

Keep the source file unchanged. Report processing failures, such as an unreadable image, separately from detection outcomes.

With `--dry-run`, `embed` reports the normalized identifier, encoding, required bit count and error correction scheme without marking the image.

## What the identifier preserves

TrustMarkID trims outer whitespace, removes one matching pair of enclosing quotes if present and trims again. The remaining identifier must be nonempty ASCII.

- Give unsigned decimal integers priority. Use UInt36 for values below 2³⁶ and UInt64 for larger values below 2⁶⁴. Reject overflow. Treat `0` as an integer and preserve a string such as `007` as text.
- Text uses the most compact applicable encoding from ASCII5, ASCII6 and ASCII7. By default, letters become uppercase. Spaces and hyphens become underscores only when the entire result fits ASCII5.
- Users can preserve case, spaces and hyphens with `--case-sensitive`, `--keep-spaces` and `--keep-dashes`. Initial trimming still applies.

For example, `acme-co` and `ACME CO` both read back as `ACME_CO` by default. Preserving the hyphen in `acme-co` changes the stored value to `ACME-CO` and raises the bit count from 40 to 46. In `acme-7`, the digit rules out ASCII5, so the hyphen survives even with the defaults.

## Watermark constraints and limits

Use model `P` for all watermark operations. Enable error correction and use binary mode for encoding and decoding. Pass the embedding strength directly as `WM_STRENGTH`, defaulting to `1.5` unless the user supplies `--strength`.

Choose the strongest error correction that fits the entire identifier, including the [four-bit prefix](spec/PAYLOAD.md#framing) and any required end bit. Reject identifiers that exceed the largest protected capacity of 75 bits. Never truncate an identifier or turn off error correction to make it fit.

The [protected prefix](spec/PAYLOAD.md#framing) copies the two TrustMark version bits that select the ECC scheme. Two type bits follow. They select ASCII5, unsigned integer, ASCII6 or ASCII7. The scheme determines the width of an unsigned integer. A detected watermark with unequal selectors, an unsupported integer width or a malformed field is `incompatible`. Only a valid frame can yield an identifier.

A successful read establishes format compatibility. It cannot identify who embedded the watermark or authenticate the image. Removal is best effort. A negative result means only that model P did not detect a watermark.

## File handling

A dry run requires no output path or model weights. `embed` and `remove` create files exclusively and refuse to overwrite any destination. A failed saved-copy check leaves the file available for inspection.
