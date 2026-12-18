---
project: https://chatgpt.com/g/g-p-{PROJECT_ID}
url: https://chatgpt.com/c/{CHAT_ID}
---

> [!IMPORTANT]
>
> **Historical exploration transcript.** This document is retained for provenance and is not authoritative for current behavior or agent instructions.

## 📗 ChatGPT Project Instructions

### Project scope

TrustMarkID develops a convenience Python wrapper around [Adobe TrustMark](https://github.com/adobe/trustmark). This wrapper is intended to be used primarily via CLI. It should use 

- TrustMark model variant "P";
- Watermark strength = 1.5 by default;
- Adaptively select the most appropriate supported data type based on encoded payload requiring the smallest payload size;
- Select the highest error correction level compatible with payload size;
- Define datatype encoding scheme using the first 4 bits of the payload.
- Supported datatypes:
    - 36 bit integer
    - 64 bit int
    - ASCII5 (encodes 0x40-0x5F)
    - ASCII6 (encodes 0x20-0x5F)
    - ASCII7

Always use binary mode. If the payload can be represented as 36-bit or 64-bit int, encode them as corresponding integers. By default (controlled via switches),

- the payload is assumed case insensitive;
- 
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

36 bit int
64 bit int
ASCII5
ASCII6
ASCII7
