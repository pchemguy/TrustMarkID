# Inspection components

> Historical source from [campaign 001_53f6fd0](README.md).

## Read statistics

The optional data path keeps the [model boundary](../../DECOMPOSITION.md#image-io-and-model-adapter) and uses the same classifier as ordinary inspection.

- `model_p.py` owns an immutable `ReadStats` containing the six scalar fields defined by the feature specification. `ModelP.decode_with_stats(image) -> tuple[Detection, ReadStats]` calls `decode` once. During that call a temporary forward hook on the instance's decoder records the 100 scores before thresholding. Detach them from the tensor and remove the hook on every exit.
- With a known positive detection, use Adobe's packet split on those same hard decisions to locate the selected BCH decoder. Read the correction locations immediately and check the scheme and limit. No second inference, correction attempt, weight load or global hook is needed. A change in the required Adobe internals is a model failure for statistics only.
- `operations.inspect_with_stats(source) -> tuple[Inspection, Scheme | None, ReadStats]` owns the image and model lifetime. The ordinary path and this path share the flag-first classification of a `Detection`. For a negative result discard any scheme hint. Only a valid typed identifier can supply a value.
- `cli.py` serializes the classification, scheme and statistics. Only a statistics read includes the identifier and encoding fields. The command-line layer receives ordinary Python values and stays independent of Adobe and PyTorch.

The existing `decode`, `inspect` and saved-copy interfaces remain unchanged. Ordinary reads and verification never access the extra model internals.
