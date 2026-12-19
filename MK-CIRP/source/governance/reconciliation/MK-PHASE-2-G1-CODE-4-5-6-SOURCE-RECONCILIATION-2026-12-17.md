# MK Phase 2 — Gate G1 Source Recovery and CODE 4 / CODE 5 / CODE 6 Reconciliation

**Record ID:** MK-P2-G1-REC-2026-12-17-001  
**Version:** 0.1.0-draft  
**Review date:** 17 December 2026  
**Repository baseline reviewed:** `main` at `08aaacd0b9e7b2672b13aecde6894408503512bb`  
**Status:** Documentary source reconciliation; unresolved allocation conflicts remain open  
**Effect:** This report does not amend an allocation, constitution, charter, division register, or appoint an owner. It does not authorise transfer, deletion, deployment, or operational acceptance.

## 1. Purpose and scope

This report advances Phase 2 Gate G1 by checking the current repository's CODE 4, CODE 5 and CODE 6 identity records against the MATRIX index files, the current-draft allocation register, and the existing MATRIX 2 / MATRIX 8 / CONTENT source-recovery records.

The review is limited to files present on the stated repository baseline. It does not authenticate offline originals, signed instruments, external approvals, historical conversations beyond repository transcriptions, or source records held outside this repository. A repository file or commit proves what the repository records; it does not by itself prove the competence of an approving authority or the completeness of an original instrument.

## 2. Executive determination

**G1 status: PARTIAL — SOURCE PROFILES LOCATED; PRIMARY ORIGINATING INSTRUMENTS AND EXACT SCHEDULES NOT FULLY RECOVERED.**

The repository preserves useful system identities and recovery summaries, but it contains incompatible CODE-to-MATRIX statements:

1. The current-draft allocation register V1.4-draft-amendment maps CODE 6 to MATRIX 1, CODE 4 to MATRIX 2, and CODE 5 to MATRIX 7.
2. CODE 6's own README and recovery-status file say its matrix grouping is unallocated and explicitly state that no matrix assignment is confirmed; the recovery-status file also says it is outside MATRIX 1.
3. CODE 4's own README and verified-baseline file say its matrix grouping is MATRIX 7.
4. The MATRIX 7 index says both CODE 4 and CODE 5 are assigned systems.
5. The MATRIX 2 index and `systems/matrix-02/README.md` identify CODE 4 as MATRIX 2's historical identifier.
6. CODE 5's own README and recovery-status file identify MATRIX 7.

These are material allocation conflicts, not safe-to-correct typographical differences. The review does not select one mapping as authoritative. The allocation register is labelled a draft amendment and cannot, by itself, substitute for the originating CODE instruments or a properly evidenced allocation decision.

The existing MATRIX 2 / MATRIX 8 / CONTENT recovery register and lineage report already identify a separate CODE 4 / MATRIX 2 / MATRIX 7 conflict and missing primary records. This report supplements those records; it does not supersede or rewrite them.

## 3. Source inventory and findings

### 3.1 CODE 4 — Global University Academic Investigation Program

| Repository source | Recorded content | Evidence limitation |
|---|---|---|
| `systems/CODE-004/README.md` | CODE 4 identity; matrix grouping stated as MATRIX 7; independent identity | Profile only; no founding charter attached |
| `systems/CODE-004/verified-baseline.md` | MATRIX 7 grouping; Version 1.1 architecture described as adopted; Version 1.2 methodology described as draft pending formal adoption; twelve divisions and nine geographical research areas reported | Summary only; exact twelve-division register, nine-area schedule, full V1.1 architecture and formal adoption evidence not recovered in this review |
| `matrices/MATRIX-7/README.md` | Lists CODE 4 and CODE 5 as two distinct systems sharing MATRIX 7 grouping | Index assertion; does not resolve CODE 4's competing MATRIX 2 assignment |
| `matrices/MATRIX-2/README.md` | Assigns Global University Academic Investigation Program to MATRIX 2; historical identifier CODE 4 | Index assertion; not the originating CODE 4 allocation instrument |
| `systems/matrix-02/README.md` | Identifies MATRIX 2 as Global University Academic Investigation Program; CODE 4 historical provenance | Current workspace profile; no authenticated CODE 4 founding/allocation decision included |
| `registers/matrix-allocation-register.md` | V1.4-draft-amendment maps MATRIX 2 to CODE 4 and MATRIX 7 to CODE 5 | Draft-amendment status; conflicts with CODE 4 and MATRIX 7 source profiles |

**Finding C4-01 — Allocation conflict: OPEN.** CODE 4 is described as MATRIX 7 in its own system files and the MATRIX 7 index, but as MATRIX 2 in the MATRIX 2 index and allocation register. No final determination is made.

**Finding C4-02 — Instrument recovery: OPEN.** Recover the complete CODE 4 founding charter, Version 1.1 adopted architecture, the formal adoption record for Version 1.1, the full Version 1.2 methodology draft and any later decision, the exact twelve-division schedule, and the nine-area schedule. Verify issuer, approving authority, version, dates, completeness and custody.

### 3.2 CODE 5 — Theory Development, Knowledge Innovation and Discipline Formation System

| Repository source | Recorded content | Evidence limitation |
|---|---|---|
| `systems/CODE-005/README.md` | CODE 5 identity; MATRIX 7 grouping; independent identity; fifteen-division structure previously stated | Primary charter and exact division register not recovered |
| `systems/CODE-005/recovery-status.md` | MATRIX 7 grouping; fifteen-division count recorded in project context; primary charter and detailed register require recovery | Count is not an authenticated schedule |
| `matrices/MATRIX-7/README.md` | Lists CODE 5 alongside CODE 4 under MATRIX 7 | Index assertion; does not establish the original CODE 5 approval or division list |
| `registers/matrix-allocation-register.md` | Maps CODE 5 to MATRIX 7 | Draft-amendment register; no CODE 5 founding instrument attached in the reviewed source set |

**Finding C5-01 — Recorded grouping: CONSISTENT IN REVIEWED PROFILES, PRIMARY AUTHORITY NOT VERIFIED.** The reviewed CODE 5 profile, recovery-status file and MATRIX 7 index all show MATRIX 7. This consistency is not a substitute for the original allocation decision.

**Finding C5-02 — Instrument recovery: OPEN.** Recover the original CODE 5 charter, originating allocation/approval record, exact fifteen-division register, version history, and any amendments. Do not invent division titles from the reported count or infer mandates from the system name.

### 3.3 CODE 6 — Business, Economics, Finance and Digital Economy Research System

| Repository source | Recorded content | Evidence limitation |
|---|---|---|
| `systems/CODE-006/README.md` | CODE 6 identity; grouping stated as unallocated independent system; twenty-division structure previously stated | Primary charter and detailed division register not recovered |
| `systems/CODE-006/recovery-status.md` | Explicitly says unallocated independent system, outside MATRIX 1; no matrix assignment confirmed; twenty-division count recorded | Recovery summary; not a primary allocation instrument |
| `registers/matrix-allocation-register.md` | Maps MATRIX 1 to Business, Economics, Finance and Digital Economy Research System, historical identifier CODE 6 | Draft-amendment register; conflicts with CODE 6's own profile and recovery-status file |
| `docs/MK/MATRIX_1_CONSTITUENT_SYSTEM_EVIDENCE_AND_COMPLIANCE_AUDIT_V1.0.md` | MATRIX 1 constituent evidence/audit record exists | Its existence alone does not authenticate CODE 6's originating allocation; the primary CODE 6 instrument remains required |

**Finding C6-01 — Allocation conflict: OPEN.** CODE 6's own records say unallocated/outside MATRIX 1, while the allocation register assigns it to MATRIX 1. Neither statement is promoted to a final determination by this report.

**Finding C6-02 — Instrument recovery: OPEN.** Recover the original CODE 6 charter, any allocation or non-allocation decision, exact twenty-division register, version history, and any subsequent change instrument. Confirm whether the “outside MATRIX 1” statement remains current or is superseded by a competent, traceable decision.

## 4. Cross-system and CONTENT lineage dependencies

The existing files below remain relevant and must be read together with this report:

- `registers/mk-matrix2-matrix8-source-recovery-register.md` — records CODE 4 charter, Version 1.1 architecture, Version 1.2 methodology, twelve-division and nine-area schedules as missing or summary-only; it also records the CODE 4 MATRIX 2/MATRIX 7 conflict.
- `governance/reconciliation/matrix2-matrix8-code4-content-lineage-report-2026-12-14.md` — records the distinct MATRIX 2 identity conflict between the Global University programme and CONTENT, and the preservation boundary for MATRIX 8.
- `governance/decisions/MK-GOV-DEC-2026-12-13-01-preserve-matrix8-content-matrix2.md` — records a preservation-first direction and explicitly states that the proposed CONTENT-as-MATRIX-2 allocation change is not yet adopted; its G1–G7 gates remain applicable.
- `systems/CONTENT/README.md` and `systems/matrix-2/README.md` — describe CONTENT's workflow scope and its MATRIX 2 grouping; technical implementation and operational acceptance are separately unverified.
- `matrices/MATRIX-8/README.md` — records MATRIX 8 Constitution V1.0 and M8-RAT-001 as the current constitutional identity, with the former CONTENT programme retained as historical provenance.

The CONTENT 15-division claim, CODE 4's reported twelve divisions, CODE 5's reported fifteen divisions, CODE 6's reported twenty divisions and MATRIX 8's constitutional twenty-division architecture are distinct claims. Do not combine, transfer or substitute these schedules.

MATRIX 8's ratified identity, constitution, schedules, divisions, offices and registers remain protected. No conclusion about constitutional compatibility or CONTENT allocation is made here.

## 5. Evidence grading

| Grade | Meaning | Application in this report |
|---|---|---|
| E0 | Not located in reviewed repository scope | Complete primary charter or decision not found |
| E1 | Profile, summary, index or assertion | CODE README files, allocation-register entries, division-count summaries |
| E2 | Approved instrument or decision located for its stated scope | Not assigned to a CODE allocation solely from the profile/index records reviewed |
| E3 | Implementation artefact/configuration located | Not assessed by this documentary reconciliation |
| E4 | Executed test and result located | Not assessed |
| E5 | Independent review and operational acceptance | Not assessed |

No CODE 4/5/6 allocation is graded as authenticated merely because a current-draft register or system README states it.

## 6. Required G1 recovery actions

| Action ID | Required evidence/action | Closure evidence | Status |
|---|---|---|---|
| G1-C4-01 | Recover CODE 4 founding charter and originating allocation decision | Complete source, provenance, approval authority, date/version and verified copy/hash | OPEN |
| G1-C4-02 | Recover CODE 4 Version 1.1 architecture and adoption evidence | Full architecture plus exact approval record | OPEN |
| G1-C4-03 | Recover CODE 4 Version 1.2 methodology and subsequent decision, if any | Complete draft and traceable adopt/reject/amend decision | OPEN |
| G1-C4-04 | Recover CODE 4 twelve-division and nine-area schedules | Exact source schedules; no reconstructed titles | OPEN |
| G1-C5-01 | Recover CODE 5 founding charter and allocation decision | Complete source and traceable approval | OPEN |
| G1-C5-02 | Recover CODE 5 exact fifteen-division schedule and version history | Original schedule and amendment lineage | OPEN |
| G1-C6-01 | Recover CODE 6 charter and allocation/non-allocation decision | Complete source and traceable approval | OPEN |
| G1-C6-02 | Recover CODE 6 exact twenty-division schedule and version history | Original schedule and amendment lineage | OPEN |
| G1-X-01 | Reconstruct dated CODE 4/5/6 allocation chronology from original decisions | Append-only dated crosswalk with source locators and no retrospective rewriting | OPEN |
| G1-X-02 | Compare all affected matrix indexes, allocation registers, team pairings and dependent paths after source recovery | Complete impact inventory and review record | OPEN |
| G1-M2M8-01 | Continue MATRIX 2 / MATRIX 8 / CONTENT source recovery under existing G1–G7 gates | Complete primary sources and exact schedules; preservation checks passed | OPEN |

**Owner:** OWNER UNASSIGNED for all actions until an authorised appointment is evidenced.  
**Due dates:** Not assigned; no deadline is invented by this report.

## 7. Controls and prohibited actions pending recovery

1. Preserve all current and historical files, paths, identifiers, commits and conflicting statements.
2. Do not rewrite CODE 4, CODE 5 or CODE 6 READMEs to force consistency.
3. Do not change the matrix-allocation register or declare a final CODE-to-MATRIX mapping on the basis of this report.
4. Do not move system directories, merge system identities, reuse retired codes or alter collaboration-team membership.
5. Do not reconstruct division titles, charters, schedules or approval decisions from counts or summaries.
6. Do not infer operational readiness from a directory entry, charter, repository commit or workflow description.
7. Any recovered source must be preserved unchanged, with source title, issuer, custody, date, version, completeness, page count/file type and SHA-256 hash where available.
8. Record later evidence append-only, including any contradictory source; do not overwrite the historical record.

## 8. Gate decision

**P2-G1 outcome: PARTIAL / CONTINUES.**

The repository profiles and the material allocation contradictions have now been cross-referenced. Primary founding instruments and exact division schedules for CODE 4, CODE 5 and CODE 6 remain unverified or unrecovered. G1 cannot be closed. No allocation or constitutional amendment is recommended or effected by this report.

**Next controlled step:** obtain and authenticate the original CODE 4, CODE 5 and CODE 6 instruments and schedules; then produce a dated decision chronology and complete affected-path impact inventory for review before any amendment is drafted.

---
*Prepared as a repository documentary reconciliation record. This file is a draft evidence aid, not a constitutional instrument, legal opinion, allocation decision, appointment, or operational acceptance.*
