## Highlights

`tmid check --stats` and `tmid read --stats` report `reencoding_distance` alongside `corrected_bits`. It counts how many of the 96 observed payload and ECC bits differ from the packet regenerated from Adobe’s recovered binary payload. The comparison uses one model pass and excludes all four version bits. Consumers that validate the JSON schema should allow seven fields in `stats`.

The [installed Adobe revision](https://github.com/adobe/trustmark/commit/4c60b9fdb4125fca3001f0803e6890a6b55371ac) rejects invalid BCH corrections involving missing error locations or untransmitted padding. In the [packet replay](https://github.com/pchemguy/TrustMarkID/tree/v0.8.0/docs/dev/reports/synthetic_false_positives/2026-12-19-03-bch-validation), 31 of the 20,480 independent unmarked files still yielded compatible identifiers. The [development tools](https://github.com/pchemguy/TrustMarkID/tree/v0.8.0/tools) generate test controls and record the installed Adobe Git commit for experiments. The [evidence review](https://github.com/pchemguy/TrustMarkID/tree/v0.8.0/docs/dev/reports/trustmark_evidence_review) covers scheme errors, repeated embedding and watermark removal.

## Installation

Use Python 3.11 or newer and Git. From the `v0.8.0` source tree, run `python -m pip install .` in a clean environment, then `tmid --help`. Installation uses the pinned Python subdirectory of Adobe’s repository. The package version `0.9.2` alone cannot identify the revision. The first image operation may download model P weights. GitHub distributes the tagged source without uploaded attachments.

## Interpretation and limits

A successful decode under a known scheme supplies a distance even when the identifier is incompatible. A negative detection or unknown scheme gives `null`. A discrepancy with the correction count remains visible and leaves the status unchanged. Zero distance means the observed protected bits agree with the recovered codeword. It cannot establish that the image was marked or that an identifier is genuine.
