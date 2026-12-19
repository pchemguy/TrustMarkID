# Matched recovery tasks

[Protocol](FEATURE-SPEC.md) · [Plan and exits](FEATURE-PLAN.md) · [Resume](HANDOFF.md)

This is the experiment's only implementation checklist. Each task depends on the immediately preceding verified task. [T-064](../../../TASKS.md) is the accepted external prerequisite. Each phase requires the preceding phase's verified integration and GitHub closure. Activate only the eligible phase. A check means the result, checks and evidence are in the corresponding commit.

All scheme tasks implement R1–R5. Verify the source hash, ID and planned frame, run the eight encodings, replay all decisions, re-read every wrong candidate and validate the ten block digests. Report the four outcomes and verify no generated images or weights enter Git. The last scheme in each phase owns that delivery milestone's tests, review, per-type report and handoff. Phase reviews verify evidence, links, counts and scope before integration.

## Phase 9 — UInt36 recovery

Branch `feature/005_657ce32-recovery/phase-9-uint36`.

### Milestone 9.1 — UInt36 results

- [x] T-065 — Measure UInt36 with BCH_SUPER and report UInt36 outcomes
    - Depends on T-064.
    - Implement and test the restartable experiment runner, replay and per-type analysis under tools/recovery. Document the commands and outputs. Run UInt36 with BCH_SUPER on 10,240 sources (81,920 reads). Save verified blocks and audit evidence under UInt36/BCH_SUPER. Review the entire type, test coverage and filter counts, and publish its report and handoff.
    - Verified [ten UInt36 blocks](../UInt36/BCH_SUPER/), 81,920 packet replays, 36,298 correct results, 29 wrong IDs reproduced, 442 incompatible and 45,151 undetected. [Issue 119](https://github.com/pchemguy/TrustMarkID/issues/119). The [type report](../UInt36/README.md) covers all 81,920 files. Source pairing, filter tables, wrong IDs, checksums, tests and lint passed.

### Milestone 9.2 — UInt36 review

- [x] T-066 — Verify UInt36 recovery and report phase 9
    - Depends on T-065.
    - Review all UInt36 evidence and the runner. Verify 10,240 distinct sources, balanced assignment, all 81,920 reads, per-block audit results, type report and delivery milestone closure. Publish the review and handoff.
    - The [UInt36 review](../UInt36/REVIEW.md) passed independent checks of all 81,920 readings, task history and reproducible reports. [Issue 120](https://github.com/pchemguy/TrustMarkID/issues/120).

## Phase 10 — UInt64 recovery

Branch `feature/005_657ce32-recovery/phase-10-uint64`.

### Milestone 10.1 — UInt64 results

- [x] T-067 — Measure UInt64 with BCH_4 and report UInt64 outcomes
    - Depends on T-066.
    - Run UInt64 with BCH_4 on 10,240 sources (81,920 reads). Save verified blocks and audit evidence under UInt64/BCH_4. Review the entire type, test coverage and filter counts, and publish its report and handoff.
    - Verified [ten UInt64 blocks](../UInt64/BCH_4/), 81,920 packet replays, 31,822 correct results, 158 wrong IDs reproduced, 872 incompatible and 49,068 undetected. [Issue 121](https://github.com/pchemguy/TrustMarkID/issues/121). The [type report](../UInt64/README.md) covers all 81,920 files. Source pairing, filter tables, wrong IDs, checksums, tests and lint passed.

### Milestone 10.2 — UInt64 review

- [x] T-068 — Verify UInt64 recovery and report phase 10
    - Depends on T-067.
    - Review all UInt64 evidence and the runner. Verify 10,240 distinct sources, balanced assignment, all 81,920 reads, per-block audit results, type report and delivery milestone closure. Publish the review and handoff.
    - The [UInt64 review](../UInt64/REVIEW.md) passed independent checks of all 81,920 readings, task history and reproducible reports. [Issue 122](https://github.com/pchemguy/TrustMarkID/issues/122).

## Phase 11 — ASCII5 recovery

Branch `feature/005_657ce32-recovery/phase-11-ascii5`.

### Milestone 11.1 — ASCII5 results

- [x] T-069 — Measure ASCII5 with BCH_SUPER
    - Depends on T-068.
    - Run ASCII5 with BCH_SUPER on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII5/BCH_SUPER.
    - Verified [ten ASCII5 blocks](../ASCII5/BCH_SUPER/), 20,480 packet replays, 9,134 correct results, 4 wrong IDs reproduced, 116 incompatible and 11,226 undetected. [Issue 123](https://github.com/pchemguy/TrustMarkID/issues/123).

- [x] T-070 — Measure ASCII5 with BCH_5
    - Depends on T-069.
    - Run ASCII5 with BCH_5 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII5/BCH_5.
    - Verified [ten ASCII5 blocks](../ASCII5/BCH_5/), 20,480 packet replays, 8,316 correct results, 15 wrong IDs reproduced, 202 incompatible and 11,947 undetected. [Issue 124](https://github.com/pchemguy/TrustMarkID/issues/124).

- [x] T-071 — Measure ASCII5 with BCH_4
    - Depends on T-070.
    - Run ASCII5 with BCH_4 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII5/BCH_4.
    - Verified [ten ASCII5 blocks](../ASCII5/BCH_4/), 20,480 packet replays, 7,955 correct results, 37 wrong IDs reproduced, 221 incompatible and 12,267 undetected. [Issue 125](https://github.com/pchemguy/TrustMarkID/issues/125).

- [x] T-072 — Measure ASCII5 with BCH_3 and report ASCII5 outcomes
    - Depends on T-071.
    - Run ASCII5 with BCH_3 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII5/BCH_3. Review the entire type, test coverage and filter counts, and publish its report and handoff.
    - Verified [ten ASCII5 blocks](../ASCII5/BCH_3/), 20,480 packet replays, 7,555 correct results, 200 wrong IDs reproduced, 405 incompatible and 12,320 undetected. [Issue 126](https://github.com/pchemguy/TrustMarkID/issues/126). The [type report](../ASCII5/README.md) covers all 81,920 files. Source pairing, filter tables, wrong IDs, checksums, tests and lint passed.

### Milestone 11.2 — ASCII5 review

- [x] T-073 — Verify ASCII5 recovery and report phase 11
    - Depends on T-072.
    - Review all ASCII5 evidence and the runner. Verify 10,240 distinct sources, balanced assignment, all 81,920 reads, per-block audit results, type report and delivery milestone closure. Publish the review and handoff.
    - The [ASCII5 review](../ASCII5/REVIEW.md) passed independent checks of all 81,920 readings, task history and reproducible reports. [Issue 127](https://github.com/pchemguy/TrustMarkID/issues/127).

## Phase 12 — ASCII6 recovery

Branch `feature/005_657ce32-recovery/phase-12-ascii6`.

### Milestone 12.1 — ASCII6 results

- [x] T-074 — Measure ASCII6 with BCH_SUPER
    - Depends on T-073.
    - Run ASCII6 with BCH_SUPER on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII6/BCH_SUPER.
    - Verified [ten ASCII6 blocks](../ASCII6/BCH_SUPER/), 20,480 packet replays, 9,063 correct results, 6 wrong IDs reproduced, 103 incompatible and 11,308 undetected. [Issue 128](https://github.com/pchemguy/TrustMarkID/issues/128).

- [x] T-075 — Measure ASCII6 with BCH_5
    - Depends on T-074.
    - Run ASCII6 with BCH_5 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII6/BCH_5.
    - Verified [ten ASCII6 blocks](../ASCII6/BCH_5/), 20,480 packet replays, 8,239 correct results, 11 wrong IDs reproduced, 185 incompatible and 12,045 undetected. [Issue 129](https://github.com/pchemguy/TrustMarkID/issues/129).

- [x] T-076 — Measure ASCII6 with BCH_4
    - Depends on T-075.
    - Run ASCII6 with BCH_4 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII6/BCH_4.
    - Verified [ten ASCII6 blocks](../ASCII6/BCH_4/), 20,480 packet replays, 8,034 correct results, 32 wrong IDs reproduced, 222 incompatible and 12,192 undetected. [Issue 130](https://github.com/pchemguy/TrustMarkID/issues/130).

- [x] T-077 — Measure ASCII6 with BCH_3 and report ASCII6 outcomes
    - Depends on T-076.
    - Run ASCII6 with BCH_3 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII6/BCH_3. Review the entire type, test coverage and filter counts, and publish its report and handoff.
    - Verified [ten ASCII6 blocks](../ASCII6/BCH_3/), 20,480 packet replays, 7,625 correct results, 110 wrong IDs reproduced, 436 incompatible and 12,309 undetected. [Issue 131](https://github.com/pchemguy/TrustMarkID/issues/131). The [type report](../ASCII6/README.md) covers all 81,920 files. Source pairing, filter tables, wrong IDs, checksums, tests and lint passed.

### Milestone 12.2 — ASCII6 review

- [x] T-078 — Verify ASCII6 recovery and report phase 12
    - Depends on T-077.
    - Review all ASCII6 evidence and the runner. Verify 10,240 distinct sources, balanced assignment, all 81,920 reads, per-block audit results, type report and delivery milestone closure. Publish the review and handoff.
    - The [ASCII6 review](../ASCII6/REVIEW.md) verified 81,920 observations, the task history and the reproducible reports. [Issue 132](https://github.com/pchemguy/TrustMarkID/issues/132).

## Phase 13 — ASCII7 recovery

Branch `feature/005_657ce32-recovery/phase-13-ascii7`.

### Milestone 13.1 — ASCII7 results

- [x] T-079 — Measure ASCII7 with BCH_SUPER
    - Depends on T-078.
    - Run ASCII7 with BCH_SUPER on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII7/BCH_SUPER.
    - Verified [ten ASCII7 blocks](../ASCII7/BCH_SUPER/), 20,480 packet replays, 9,028 correct results, 7 wrong IDs reproduced, 111 incompatible and 11,334 undetected. [Issue 133](https://github.com/pchemguy/TrustMarkID/issues/133).

- [x] T-080 — Measure ASCII7 with BCH_5
    - Depends on T-079.
    - Run ASCII7 with BCH_5 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII7/BCH_5.
    - Verified [ten ASCII7 blocks](../ASCII7/BCH_5/), 20,480 packet replays, 8,313 correct results, 13 wrong IDs reproduced, 159 incompatible and 11,995 undetected. [Issue 134](https://github.com/pchemguy/TrustMarkID/issues/134).

- [x] T-081 — Measure ASCII7 with BCH_4
    - Depends on T-080.
    - Run ASCII7 with BCH_4 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII7/BCH_4.
    - Verified [ten ASCII7 blocks](../ASCII7/BCH_4/), 20,480 packet replays, 7,856 correct results, 43 wrong IDs reproduced, 206 incompatible and 12,375 undetected. [Issue 135](https://github.com/pchemguy/TrustMarkID/issues/135).

- [x] T-082 — Measure ASCII7 with BCH_3 and report ASCII7 outcomes
    - Depends on T-081.
    - Run ASCII7 with BCH_3 on 2,560 assigned sources (20,480 reads). Save verified blocks and audit evidence under ASCII7/BCH_3. Review the entire type, test coverage and filter counts, and publish its report and handoff.
    - Verified [ten ASCII7 blocks](../ASCII7/BCH_3/), 20,480 packet replays, 7,580 correct results, 175 wrong IDs reproduced, 372 incompatible and 12,353 undetected. [Issue 136](https://github.com/pchemguy/TrustMarkID/issues/136). The [type report](../ASCII7/README.md) covers all 81,920 files. Source pairing, filter tables, wrong IDs, checksums, tests and lint passed.

### Milestone 13.2 — ASCII7 review

- [x] T-083 — Verify ASCII7 recovery and publish the combined analysis
    - Depends on T-082.
    - Review all ASCII7 evidence and the runner. Verify 10,240 distinct sources, balanced assignment, all 81,920 reads, per-block audit results, type report and delivery milestone closure. Publish the review and handoff. Verify all 14 cells and 409,600 observations, matched text cohorts and control references. Publish the final analysis, case records, policy comparisons and limits.
    - The [ASCII7 review](../ASCII7/REVIEW.md) verified 81,920 observations, the task history and the reproducible reports. The [combined analysis](../README.md) covers all 409,600 primary reads and the separate unmarked control. [Issue 137](https://github.com/pchemguy/TrustMarkID/issues/137).
