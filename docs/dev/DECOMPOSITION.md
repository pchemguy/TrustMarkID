# TrustMarkID component design

The [`tmid` command line](PROJECT.md#working-with-an-image) is the public interface. The Python signatures below describe how the five [components](ARCHITECTURE.md#responsibilities-and-dependencies) work together inside the package.

## Command line and application operations

The console entry point `tmid.cli:main` reads the process arguments when `argv` is omitted. It parses paths and options, keeps the identifier as a string so that `007` survives, and translates results and failures into output and exit status. The application exposes `inspect`, `inspect_with_stats`, `embed` and `remove` to the CLI and re-exports the codec's `plan` function.

```python
def main(argv: Sequence[str] | None = None) -> int: ...

def plan(
    identifier: str,
    *,
    case_sensitive: bool = False,
    keep_spaces: bool = False,
    keep_dashes: bool = False,
) -> EncodingPlan: ...

def inspect(source: Path) -> Inspection: ...

def inspect_with_stats(source: Path) -> tuple[Inspection, Scheme | None, ReadStats]: ...

def embed(
    source: Path, output: Path, plan: EncodingPlan, *, strength: float = 1.5
) -> None: ...

def remove(source: Path, output: Path) -> Inspection: ...
```

| Command | Calls and result |
| --- | --- |
| `check` | Call `inspect` and report the classification. |
| `read` | Call `inspect` and display the stored value only for a compatible identifier. |
| `check --stats` and `read --stats` | Call `inspect_with_stats` once and serialize the [measured result](SPEC.md#read-statistics). |
| `embed --dry-run` | Call `plan` and report the stored value, kind, required bits and scheme. Stop before image I/O and model initialization. |
| `embed` | Call `plan` once. Pass the resulting plan and embedding strength to `embed`. A normal return means the saved copy passed verification. |
| `remove` | Call `remove` and report whether the saved copy still contains a detectable watermark. |

## Identifier codec

The codec owns the following immutable values. Its only dependency is the Python standard library.

| Type | Representation and invariant |
| --- | --- |
| `Kind` | An enum with members `UInt36`, `UInt64`, `ASCII5`, `ASCII6` and `ASCII7`. Each member has a two-bit `code` and a `width` in bits. Both integer kinds use `01`, with distinct widths of 36 and 64 bits. |
| `Identifier` | `kind: Kind` and `value`. The value is an `int` for unsigned integers and a `str` for text. Equality compares both fields. |
| `Scheme` | An enum with a protected capacity in bits for each member. The codec tries `BCH_SUPER`, `BCH_5`, `BCH_4` and `BCH_3` in that order. Both directions use the same capacities. |
| `EncodingPlan` | `identifier: Identifier`, `required_bits: int`, `scheme: Scheme` and `bits: str`. The count excludes padding. The binary string includes padding and fills the chosen capacity. |

`plan` applies the [integer and text rules](PROJECT.md#what-the-identifier-preserves) and counts the four-bit prefix, value and any end bit. It selects the first scheme that fits. The codec's `_SELECTORS` table maps scheme names to the two selector bits. The encoder writes those bits followed by `Kind.code` and the [value field](spec/PAYLOAD.md#framing). Invalid input, integer overflow and excess length raise `IdentifierError` before any model call.

For example, `plan("acme-7")` discards the tentative underscore when the digit rules out ASCII5. Its result contains `Identifier(Kind.ASCII6, "ACME-7")`, 40 required bits and `Scheme.BCH_SUPER`. The six characters fill the space after the `0010` prefix exactly.

The application calls the inverse operation only after a positive detection with a known scheme.

```python
def unpack(bits: str, scheme: Scheme) -> Identifier: ...
```

`unpack` validates the binary string and its length against the detected scheme. It checks `bits[:2]` against `_SELECTORS[scheme]` before interpreting `bits[2:4]`. The field starts at `bits[4:]`. For `01`, `_INTEGER_BY_SCHEME` selects UInt36 for `BCH_SUPER` and UInt64 for `BCH_4`. Unsigned integers occupy the whole field. For the other three codes, `_TEXT_BY_CODE` supplies the character kind. ASCII5 and ASCII7 use an end bit, so a final zero-valued character such as `@` in ASCII5 survives. ASCII6 uses zero padding because input trimming excludes trailing spaces. A selector mismatch, unsupported integer width or malformed frame raises `PayloadError`. Decoding never reapplies normalization.

## Image I/O and model adapter

The application owns the lifetime of each image. `Path` is a filesystem path and `Image` is a Pillow image.

```python
def load(path: Path) -> Image: ...
def save_new(path: Path, image: Image) -> None: ...

class ModelP:
    def __init__(
        self, *, scheme: Scheme | None = None, remover: bool = False
    ) -> None: ...

    def decode(self, image: Image) -> Detection: ...
    def decode_with_stats(self, image: Image) -> tuple[Detection, ReadStats]: ...
    def encode(self, image: Image, bits: str, *, strength: float) -> Image: ...
    def remove(self, image: Image) -> Image: ...
```

`load` opens the source read-only, fully loads the image and closes the file. `save_new` opens the destination for exclusive creation, writes through that handle and closes it before returning. The application closes all images it receives, including on failure.

Each command that processes an image creates one `ModelP`. The adapter imports Adobe TrustMark on demand, selects model `P`, enables error correction and loads the remover only when requested. It checks each required model because [a failed download can leave a model unset](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L153-L161). The adapter borrows input images. Encoding and removal return new images.

- For embedding, construct `ModelP(scheme=plan.scheme)` and pass `plan.bits` to `encode`. It checks that `len(bits)` equals Adobe's configured capacity, uses binary mode and passes `strength` unchanged as `WM_STRENGTH`.
- `decode` uses binary mode and maps Adobe's [payload, detection flag and version](https://github.com/adobe/trustmark/blob/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python/trustmark/trustmark.py#L451-L458) to an immutable `Detection` record with `detected: bool`, `bits: str` and `scheme: Scheme | None`. Only the returned version determines the decoded scheme. An unknown version maps to `None`.
- `remove` requires `remover=True` and calls Adobe's `remove_watermark`. The embedding strength option belongs to `embed`.

## Inspection and verification

The application defines `Inspection` as the union of `Identifier` and the two-member enum `InspectionStatus`. Its shared inspection operation accepts an image and the command's model.

```python
def inspect_image(image: Image, model: ModelP) -> Inspection: ...
```

1. Call `model.decode`. If the detection flag is false, return `NOT_DETECTED` without parsing the bits.
2. For a positive detection with an unknown scheme, return `INCOMPATIBLE`.
3. Otherwise call `unpack`. Return the identifier on success and map only `PayloadError` to `INCOMPATIBLE`.

`inspect` loads the source and calls `inspect_image`. Both writing operations transform the source, call `save_new`, reload the output with `load` and call `inspect_image` with the same model instance. Embedding raises `VerificationError` if the result differs from `plan.identifier`. Removal returns the inspection result. Both `INCOMPATIBLE` and a decoded identifier mean a watermark remains detectable.

Image I/O reports file and image failures as `ImageError`. The adapter reports model initialization, capacity and inference failures as `ModelError`. Both propagate to the CLI as processing errors, including during readback. A failed inspection cannot establish that a mark is absent.

## Read statistics

The optional data path keeps the [model boundary](#image-io-and-model-adapter) and uses the same classifier as ordinary inspection.

- `model_p.py` owns an immutable `ReadStats` containing the seven scalar fields defined by the [statistics contract](SPEC.md#statistics-fields). `ModelP.decode_with_stats(image) -> tuple[Detection, ReadStats]` calls `decode` once. During that call a temporary forward hook on the instance's decoder records the 100 scores before thresholding. Detach them from the tensor and remove the hook on every exit.
- With a known positive detection, use Adobe's packet split on those same hard decisions to locate the selected BCH decoder. Read the correction locations immediately and check the scheme and limit. No second inference, correction attempt, weight load or global hook is needed. A change in the required Adobe internals is a model failure for statistics only.
- `_reencoding_distance` accepts the hard decisions, exact binary payload, detected scheme and Adobe version. Use a fresh `DataLayer` in binary mode with that version. Verify the returned packet is 100 binary values and matches the payload and selected scheme. Count differences at zero-based positions 0 through 95. Return a Python integer. The adapter uses `None` for all four BCH fields when the detection or scheme is unavailable. An invalid required measurement raises `ModelError`.
- `operations.inspect_with_stats(source) -> tuple[Inspection, Scheme | None, ReadStats]` owns the image and model lifetime. The ordinary path and this path share the flag-first classification of a `Detection`. For a negative result discard any scheme hint. Only a valid typed identifier can supply a value.
- `cli.py` serializes the classification, scheme and statistics. Only a statistics read includes the identifier and encoding fields. The command-line layer receives ordinary Python values and stays independent of Adobe and PyTorch.

Ordinary `decode`, `inspect` and saved-copy verification do not install the measurement hook. A measured inspection retains the known scheme and statistics on a selector mismatch.

## Independent checks

- Exercise the codec with known bit strings as well as round trips. Exercise all 16 prefixes at each detected width. Verify rejection of every unequal selector and both invalid integer combinations. Include `007`, `A@`, `acme-7`, integer boundaries and the 76-bit text value `012345678901`.
- Substitute a model with controlled decode results to check all three inspection outcomes and a saved identifier with the right displayed value but the wrong type.
- Use temporary files to check exclusive creation and reopening. Test the adapter against Adobe separately to verify scheme mapping, the strength argument and saved-image recovery.
