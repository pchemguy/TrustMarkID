# Identifier framing

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-6--ecc-scheme-parity) alone controls product tasks.

## Codec

The [identifier codec](../../DECOMPOSITION.md#identifier-codec) owns scheme parity. `Kind.value` is a three-character binary string. `Scheme` identifies the protected capacity. A private codec mapping gives the two selector bits for each named scheme. A single helper computes their XOR for both directions. Scheme identity is independent of enum order, payload length and decoder indices.

`plan` counts four prefix bits plus the field and any end bit. It selects a scheme, then writes its parity bit, the type code and the field, followed by enough zeros to reach the exact scheme capacity. `EncodingPlan.required_bits` includes the prefix and excludes padding.

`unpack` checks length and binary syntax, compares bit zero with the parity of the detected scheme, reads the code from bits one through three, and parses the value starting at bit four. A mismatch, reserved code or invalid value raises `PayloadError`. The decoder does not normalize stored text.

## Operations

The [inspection operation](../../DECOMPOSITION.md#inspection-and-verification) considers the flag and known scheme before payload validation. It maps a parity failure to `INCOMPATIBLE`. This operation serves plain and measured reads and both writers' saved-copy checks. Only the codec needs production logic for the protected prefix. The measured path retains raw decoder and BCH measurements for known positive detections. It exposes no guessed identifier.
