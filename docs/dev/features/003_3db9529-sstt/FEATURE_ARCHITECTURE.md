# Scheme selection and inspection

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-7--protected-scheme-selector) alone controls product tasks.

## Responsibilities

The [codec](../../DECOMPOSITION.md#identifier-codec) chooses the strongest fitting scheme and writes its two-bit selector into the protected payload. The [adapter](../../SPEC.md#model-boundary) configures Adobe for that scheme on write. Adobe supplies the BCH bits and the unprotected four-bit version field. On read, Adobe chooses a decoder before TrustMarkID inspects the recovered payload.

The adapter returns the detected scheme independently of the encoding plan. The codec requires an exact match between this scheme and the protected selector before interpreting the type code. Mismatches and invalid type/width combinations use the same payload failure path as malformed fields.

## Consumers

The [shared inspection operation](../../DECOMPOSITION.md#inspection-and-verification) owns classification for both readers and for verification of saved copies. A negative flag takes precedence. A successful BCH decode can provide statistics even if the protected selector fails inspection. The CLI receives only the classification, optional identifier, scheme and measurements it needs for the command.
