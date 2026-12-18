# Inspection results with statistics

> Historical source from [campaign 001_53f6fd0](README.md).

See the [component design](FEATURE_DECOMPOSITION.md#read-statistics).

## Read statistics

`tmid check --stats IMAGE` and `tmid read --stats IMAGE` accept the option before or after the image. The option belongs only to these commands. Without it, the [ordinary results](../../SPEC.md#command-results) apply unchanged.

For each completed inspection, print one newline-terminated JSON object on standard output and leave standard error empty. Include `status`, `scheme` and `stats`. Only `read` adds `identifier` and `encoding`. A compatible ID is a JSON string in its stored form, including unsigned decimal integers. JSON handles escaping directly. Use the exact [kind and scheme names](../../spec/PAYLOAD.md#framing). On an unusable read both ID fields are null.

| Status | Scheme | Correction fields | Check exit | Read exit |
| --- | --- | --- | ---: | ---: |
| `compatible` | Detected name | Measured | 0 | 0 |
| `incompatible`, known scheme | Detected name | Measured | 0 | 1 |
| `incompatible`, unknown scheme | null | null | 0 | 1 |
| `not-detected` | null | null | 0 | 1 |

An invalid invocation returns 2. Processing failures return 3. Both leave stdout empty and print a diagnostic on stderr. If a required measurement cannot be obtained reliably, fail the statistics request as a model error. Never replace a failed measurement with zero.

### Statistics fields

The `stats` object always contains exactly these six keys. Use finite JSON numbers when available. The three signal measurements use the magnitudes of the single model P inference's 100 pre-threshold scores. They are model-specific diagnostics and have no probability interpretation.

| Key | Definition |
| --- | --- |
| `mean_abs_logit` | Arithmetic mean of the 100 magnitudes. |
| `p10_abs_logit` | Linear tenth percentile. Sort ascending and interpolate at zero-based index 9.9, 90% of the way from the tenth to the eleventh value. |
| `schema_min_abs_logit` | Minimum magnitude of the final two scores. Adobe uses those two bits to select the scheme. |
| `corrected_bits` | Integer count of BCH corrections across data and parity in this decode, excluding the four version bits. |
| `correction_capacity` | Integer correction limit in bits for the detected scheme. BCH_SUPER allows 8, BCH_5 allows 5, BCH_4 allows 4 and BCH_3 allows 3. |
| `ecc_utilization` | `corrected_bits / correction_capacity` as a fraction from 0 through 1. |

The correction fields are the final three rows. Report them even if an otherwise successful BCH decode yields an invalid TrustMarkID frame. A negative flag takes precedence over any apparent payload or decoder state. Version errors can select the wrong scheme. These counts describe the decoder's actions and cannot reveal every error relative to an unknown original.

A valid output for `read --stats` with illustrative scores is

```json
{"status":"compatible","scheme":"BCH_SUPER","identifier":"007","encoding":"ASCII6","stats":{"mean_abs_logit":7.1,"p10_abs_logit":2.3,"schema_min_abs_logit":7.4,"corrected_bits":3,"correction_capacity":8,"ecc_utilization":0.375}}
```

For acceptance, magnitudes 0 through 99 in order must give 49.5, 9.9 and 98. Verify zero and full utilization, payload and parity corrections, all four schemes, incompatible and negative detections, and one decode per request. Reject missing or repeated score captures, nonfinite values, unexpected shapes and inconsistent correction state. Remove the hook even on failure. Check unflagged reads and both writers without that hook.
