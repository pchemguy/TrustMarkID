# Identifier codec

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-7--protected-scheme-selector) alone controls product tasks.

## Scheme and type

The codec stores a two-character selector for each `Scheme`. Use this one lookup in both directions. `Kind` distinguishes all five typed values so a saved-copy comparison can distinguish UInt36 from UInt64. The wire code `01` is shared. Represent the four wire codes independently of the five enum identities.

`plan` counts the four prefix bits, field and required end bit before padding. Once a scheme fits, concatenate its selector, type code and field, then fill the exact capacity with zeros. Use binary strings to retain leading zeros.

## Decoding

`unpack(bits, scheme)` validates the exact binary length, compares `bits[:2]` to the selector for `scheme`, then reads `bits[2:4]`. Dispatch `01` by detected scheme to UInt36 or UInt64. Reject a scheme without an integer representation. Text uses the indicated width and field grammar. The field starts at `bits[4:]` for all kinds.

All frame violations raise `PayloadError`. The [classifier](../../DECOMPOSITION.md#inspection-and-verification) translates this error to `INCOMPATIBLE`. The adapter, operations and CLI require no separate interpretation of a prefix. Their boundaries are defined in the [component design](../../DECOMPOSITION.md).
