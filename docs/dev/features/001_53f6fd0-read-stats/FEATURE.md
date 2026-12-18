# Read statistics

> Historical source from [campaign 001_53f6fd0](README.md).

A distributor testing marked copies needs to know how much correction a read required and whether the model's bit decisions were close to the threshold. Two copies can yield the same ID even when the decoder had to repair several bits in one of them.

Use `tmid check --stats IMAGE` to obtain a classification and measurements without disclosing the identifier. Use `tmid read --stats IMAGE` to obtain the same measurements with the stored ID when available. Each command emits a single JSON object so scripts can compare copies.

## Measurements

- Summarize all 100 raw decisions with the mean and tenth percentile of the absolute decoder scores. Show the weaker of the two scheme-selection decisions separately.
- Show the number of BCH corrections, the scheme's capacity in bit errors and the fraction used. Count both payload and parity errors.
- Keep signal measurements on a negative detection. Use null values for unknown correction information. A valid zero means a decoder had no errors to correct.

## Compatibility and limits

Keep existing commands, exit codes and outputs intact when the option is absent. Measure the same inference that produced the result. Keep model P, binary mode, error correction, the [payload format](../../spec/PAYLOAD.md) and existing input rules.

The measurements can help diagnose a weak read. They do not estimate the probability that the identifier is correct, authenticate the image or measure visible changes. The option does not change classification or rescue a failed read.
