# TrustMarkID specification review

## Current gate

**Ready.** The main specification covers ordinary and instrumented inspection. See [Revision 2](#revision-2) for the reviewed inputs and disposition.

## Original gate at project preparation

**Ready for human review.** The specification and identifier format conform to the accepted design. Both findings are resolved. [Human acceptance](DOCS_PREPARATION.md#decisions-and-evidence) remains a separate prerequisite for planning. This review covers documents and reference calculations. It establishes no runtime, image quality or model performance results.

| Reviewed contract | Current Git blob |
| --- | --- |
| [SPEC.md](SPEC.md) | `0214435daa5d2a60816160e82abe1c84f893f302` |
| [spec/PAYLOAD.md](spec/PAYLOAD.md) | `99151d297c23412faea72fbe5972fdac40ed39b6` |

The governing inputs at [9ec3ad66](https://github.com/pchemguy/TrustMarkID/commit/9ec3ad66f327bd3e63959d2a62ccec8378e8b0c1) match the local and GitHub copies. The exploration notes supply the concrete format and examples.

| Input | Git blob |
| --- | --- |
| [PROJECT.md](PROJECT.md) | `a621be9e9e4d8213c09c40a3dd5398e058677549` |
| [ARCHITECTURE.md](ARCHITECTURE.md) | `a4cee17d0bf6b997b8752eb02003f40cd309fbd4` |
| [DECOMPOSITION.md](DECOMPOSITION.md), including the data model and internal APIs | `512234fd28e364038605a6bbd270c6a596fb866c` |
| [Exploration Notes.md](https://github.com/pchemguy/TrustMarkID/blob/9ec3ad66f327bd3e63959d2a62ccec8378e8b0c1/Exploration%20Notes.md) | `485bb07f9743dbbe885e542f6c707810e1c6d794` |

## Initial review

Codex reviewed the two drafts on 2026-12-18. The initial Git blob IDs were `7b7968724ece853f7c43d89806a315683ad9ff27` for SPEC and `568ee2abed956efc678ee641516e18ef42b0ba8c` for the identifier format.

| Design responsibility | Contract coverage and assessment |
| --- | --- |
| [Project outcomes](PROJECT.md#working-with-an-image) and [command line](DECOMPOSITION.md#command-line-and-application-operations) | Traced all four commands and the dry run through [invocation](SPEC.md#invocation), [results](SPEC.md#command-results) and [acceptance](SPEC.md#acceptance). Only a compatible read can print an identifier. Detection does not authenticate an image. |
| [Codec and immutable types](DECOMPOSITION.md#identifier-codec) | Matched `plan` and `unpack` to [selection](spec/PAYLOAD.md#choosing-the-stored-identifier), [framing](spec/PAYLOAD.md#framing) and [validation](spec/PAYLOAD.md#reading-a-frame). All five kinds and four schemes have one format definition. Planning requires only the standard library. |
| [Model adapter](DECOMPOSITION.md#image-io-and-model-adapter) | Checked the [model boundary](SPEC.md#model-boundary) against the pinned [Adobe source](https://github.com/adobe/trustmark/tree/4c60b9fdb4125fca3001f0803e6890a6b55371ac/python). Verified model selection, lazy loading, version mapping, protected lengths, binary calls, direct strength forwarding and removal defaults. |
| [Application inspection](DECOMPOSITION.md#inspection-and-verification) | Traced the [inspection table](SPEC.md#inspection) from the detection flag through unknown versions, invalid frames and typed success. Verification compares both fields. Removal counts either positive outcome. |
| [Image I/O and ownership](ARCHITECTURE.md#saved-copies) | Checked [file handling](SPEC.md#image-files) for exclusive creation, simultaneous destination creation, close before reopening, failures after creation, resource release and source preservation. |

| Finding | Consequence | Disposition |
| --- | --- | --- |
| S1 · SPEC, Model boundary | “Unusable API result” could include a corrupt bit string. The same detected mark could then yield a processing error or an incompatible result. | Resolved in Revision 1 |
| S2 · Identifier format, Acceptance examples | The Markdown renderer stripped both outer spaces from the combined-switch input. Input and result looked identical, hiding the trimming requirement. | Resolved in Revision 1 |

## Revision 1

The specification corrections produced the two current blobs above. Governing inputs stayed unchanged.

- **S1.** Distinguished an invalid API response from a malformed payload inside a valid response. Rechecked all four inspection rows and the ten CLI result rows. A missing result field causes a processing error. A positive flag with an unknown version or invalid frame still counts as detection.
- **S2.** Enclosed the input in literal quotes. Parsed both contracts as GitHub-flavored Markdown with Pandoc and confirmed that the spaces survive inside the quotes. Checked all eight tables, both code blocks, list structure, local links and anchors.
- Compared all 11 cases with the notes, recalculated their bit counts and first fitting schemes, and derived all 12 text limits from the four capacities. Checked the eight 40-bit frames by independent field arithmetic, the three partial padding bits at 61 bits and the 68-bit UInt64 boundary. Parsed the dry-run JSON and matched it to the `acme-7` case.

No technical blocker remains. The CLI stream and status conventions, valid strength range, image format and metadata policy, and treatment of incomplete files are proposed public behavior. Planning, implementation checks and user guidance depend on the accepted choices.

## Revision 2

Rechecked purpose, interfaces, responsibility boundaries and command outcomes. Both opt-in paths use one classification and report six finite measurements or the specified null values. The table distinguishes missing correction evidence from zero. A read keeps its exit code and check never returns an ID. Recomputed the interpolated percentile and the example ratio. Default streams, writes, frame representation, model configuration and image handling are unchanged.

Reviewed [PROJECT](PROJECT.md) `cb65e77652a420be90b296c630f1f5360556d4d4`, [ARCHITECTURE](ARCHITECTURE.md) `f0e50c6410353b6944473b2c39bb887f63fa584e`, [DECOMPOSITION](DECOMPOSITION.md) `7967e716e75aee2498f39f44fd74ed209448c1a3`, [SPEC](SPEC.md) `1be5570adfe53e2c244f52273380b7807003de3e`, [spec/PAYLOAD](spec/PAYLOAD.md) `99151d297c23412faea72fbe5972fdac40ed39b6`. Earlier resolved findings remain closed. No new blocker. The [accepted change](https://github.com/pchemguy/TrustMarkID/tree/cbf27ec132c832ebbbded0552f8cb126a8b378a9/docs/dev) supplies the feature contract and acceptance criteria.
