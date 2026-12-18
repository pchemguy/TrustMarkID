# ECC scheme parity

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-6--ecc-scheme-parity) alone controls product tasks.

A TrustMarkID reader checks that a detected watermark's scheme agrees with the parity bit in its protected payload. The first payload bit is the XOR of the two bits that select Adobe's BCH scheme. The next three bits identify the data type. The prefix occupies four bits. The value, end bit where needed and zero padding fill the selected capacity.

The encoder uses the strongest scheme that fits. The reader accepts an ID only after parity, type and value checks succeed. A mismatch is a detected but incompatible watermark. The reader suppresses the ID. Measured reads can report the selected decoder's work. Embedding requires a valid readback and removal reports every surviving detection.

A matching bit cannot establish recovery or authenticity. Adobe selects a decoder before TrustMarkID sees the payload. A change in either selector bit toggles the expected parity. A change in both leaves it unchanged. There is no scheme search, parity repair or user override.

Model P, binary ECC, identifier normalization, strength, character limits, image handling, command options and the six statistics follow the [project contract](../../SPEC.md). The [encoding design](../../DECOMPOSITION.md#identifier-codec) and [payload specification](../../spec/PAYLOAD.md) govern field widths and text rules.
