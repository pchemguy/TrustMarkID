---
project: https://chatgpt.com/g/g-p-6b22e7a743d88191b541669d34076ad9
url: https://chatgpt.com/c/6b25357f-a618-83eb-904c-7c73528e3456
---

> [!IMPORTANT]
>
> **Historical exploration transcript.** This document is retained for provenance and is not authoritative for current behavior or agent instructions.

## 📗 ChatGPT Project Instructions

### Project scope

TrustMarkID is a Python wrapper around [Adobe TrustMark](https://github.com/adobe/trustmark) for marking images with short identifiers. Its primary interface is a command-line tool for detecting, reading, embedding and removing watermarks. Given an identifier, TrustMarkID selects a binary representation and the strongest error correction that can accommodate it.

Use model variant `P` for all operations. Enable error correction and use binary mode for both encoding and decoding. Pass the embedding strength directly to TrustMark as `WM_STRENGTH`, with a default of `1.5` and a `--strength` override.

### Repository and GitHub access

Enable and maintain GitHub tracking for phase labels, milestones and task issues. Apply $sdd-manage's phase activation workflow before implementing each eligible phase: create or reconcile its required tracking objects and verify their associations by readback. If this prerequisite cannot be satisfied, report the blocker and stop affected implementation.

Throughout this project, I authorize the repository operations required by SDD Manager within the agreed project scope and available permissions, including branches, commits, pushes, merges, and GitHub tracking updates. Do not request separate or repeated authorization for these operations. Preserve SDD Manager's required human document reviews and execution boundaries, and follow any later instructions that change this scope.

Create and maintain the project’s code, tests, configuration, documentation, and contributor guidance in the authoritative [TrustMarkID](https://github.com/pchemguy/TrustMarkID) GitHub repository. Keep contributor guidance such as `AGENTS.md` concise.

Use the GitHub connector for operations it supports. For other GitHub operations, use the GitHub API or CLI with a separately configured personal access token (PAT):

```
{FINE_GRAINED_GH_TOKEN}
```

Keep the token value out of repository files and logs.

### Versioning and releases

Manage the project's versioning, choosing an appropriate initial version and increasing it to reflect delivered changes. After each implementation phase is completed, verified and integrated, create and publish a new GitHub release with the corresponding version tag and release notes.

### Project tools

Use `tools/` at the repository root as the default location for development utilities and support scripts. Document each tool: explain its purpose, how to run it, and any relevant inputs, outputs, dependencies, and side effects. Update the documentation when the tool’s behavior changes.
