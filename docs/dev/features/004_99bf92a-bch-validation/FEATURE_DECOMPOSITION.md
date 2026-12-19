# BCH validation components

**Campaign evidence.** The [archive index](README.md) identifies the current owners.

The [component design](../../DECOMPOSITION.md) applies with these responsibilities.

| Owner | Input and output | Failure behavior |
| --- | --- | --- |
| Build metadata | Adobe Git SHA and Python subdirectory become a direct distribution requirement | A build must preserve the revision |
| Experiment tool | Installed distribution metadata becomes a JSON record with full Git commit, requested revision and package version | Reject missing or unverifiable Adobe Git provenance before the run |
| `ModelP.decode_with_stats` | One score vector and the original detection become a `Detection` and `ReadStats` with `reencoding_distance: Optional[int]` | A required packet that cannot be encoded reliably raises `ModelError` |
| Inspection and CLI | Forward the value to both measured commands even on incompatible frames | Apply the existing command result and stream rules |

Keep the codec independent of Adobe. Scheme sizes already belong to `Scheme`. Adobe owns parity construction. Negative and unknown-scheme reads bypass the packet comparison. No database, network endpoint, mutable public model or separate API artifact is needed.
