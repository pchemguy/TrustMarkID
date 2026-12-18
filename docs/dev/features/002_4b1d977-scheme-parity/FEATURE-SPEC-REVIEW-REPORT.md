# Specification review

**Campaign evidence.** [Scope and owners](README.md). The [main checklist](../../TASKS.md#phase-6--ecc-scheme-parity) alone controls product tasks.

**Ready.** The four selectors produce XOR values 0, 1, 1, 0. All five codes are distinct and three remain reserved. Recalculated 4 + 36 and 4 + 64 bit vectors and verified the protected and unprotected fields do not overlap. The command matrix covers failures, negative and unknown results, detected incompatibility, statistics privacy and both writer outcomes.

## Reviewed inputs

[FEATURE](FEATURE.md) `bc2fd000f2ba345aba56d37628e25e5269507174`, [FEATURE_DECOMPOSITION](FEATURE_DECOMPOSITION.md) `2b3f88c6a44fde48a0ed30451ded76f44e3fade2`, [FEATURE-SPEC](FEATURE-SPEC.md) `3800f65468d843898541a462efeb5a88adcc9151`, [SPEC](../../SPEC.md) `1be5570adfe53e2c244f52273380b7807003de3e`, [spec/PAYLOAD](../../spec/PAYLOAD.md) `99151d297c23412faea72fbe5972fdac40ed39b6`.

## Disposition

The feature contract owns the prefix, including every fixed frame's high bit. The main format supplies normalization and field grammar. The main contract and fixtures must use the same high bit when published. No blocker.
