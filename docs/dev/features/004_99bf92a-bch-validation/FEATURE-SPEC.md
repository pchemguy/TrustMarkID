# Corrected BCH and packet distance contract

**Campaign evidence.** The [archive index](README.md) identifies the current owners.

## Installation and experiments

The wheel and source package require `trustmark @ git+https://github.com/adobe/trustmark.git@4c60b9fdb4125fca3001f0803e6890a6b55371ac#subdirectory=python`. The [upstream correction](https://github.com/adobe/trustmark/commit/d513671a8f22d89fd943ce39da6baff787a5ac45) is present at this revision. Use a clean installation with Git. Existing installations can have the same package version.

`python tools/record_trustmark.py RECORD [SCRIPT [ARG ...]]` records the installed Adobe distribution before an experiment. Read the Git origin, Python subdirectory and full commit from installation metadata. Accept an explicit branch such as `main`. Write UTF-8 JSON with `version`, `commit_id` and `requested_revision` (null when unspecified). Exclude credentials, arbitrary source URLs and script arguments. Fail without launching on a missing or unverified revision, wrong origin, unavailable output or existing record. If given a script, run it with the same interpreter and forward its exit status. Preserve the record on failure. Archive this file with each new run.

## Inspection

Use the corrected dependency for ordinary and measured operations. Apply [command rules](../../SPEC.md#command-results) and the [framing contract](../../spec/PAYLOAD.md#framing) to Adobe's returned detection. Under `--stats`, include `reencoding_distance` on both commands.

1. Use the same inference as detection. Form hard bits with `score > 0`, including zero as a zero bit.
2. On a negative flag or unknown scheme, return null for the four BCH measurements. Retain the signal values.
3. On a known positive, require the exact binary payload length of the detected scheme. Encode that full payload under that scheme. Compare the first 96 positions of the observed and encoded packets. Exclude all four version positions. Emit the number of differing positions as an integer from 0 to 96, including on a structurally incompatible TrustMarkID frame.
4. Preserve correction count, capacity, utilization and status independently. Do not cap distance at capacity or reject a difference between the two counts. For an unusable reference packet return the model failure exit 3, empty stdout and a diagnostic.

Exercise each scheme, prefix and parity errors, zero distance, version exclusions, a discrepancy, unknown and missing data, corrupt measurements, incompatible frames, the captured invalid packets and both installed commands. Ordinary commands never perform a reference encoding.
