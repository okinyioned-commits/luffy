# MK SYSTEM — Project Identification and Code Register

**Register ID:** MK-REG-PRJ-001  
**Version:** 1.3.0-draft  
**Prepared:** 14 December 2026  
**Status:** Updated following repository-wide project/work-package inventory; accountable leads and external approvals remain independently controlled  
**Companion standard:** [MK SYSTEM — MATRIX Identity and Code Standard](../governance/mk-matrix-identity-and-code-standard.md)

> This register is an index, not a constitutional ratification or external approval instrument. The current MATRIX mapping is governed by `registers/matrix-allocation-register.md` Version 1.2. Do not infer ownership from a collaboration list.

## 1. Current system code crosswalk

| MATRIX | Current system identity | Historical identifier |
|---|---|---|
| MATRIX 1 | Business, Economics, Finance and Digital Economy Research System | CODE 6 |
| MATRIX 2 | Global University Academic Investigation Program | CODE 4 |
| MATRIX 3 | Geographical Research System | CODE 8 |
| MATRIX 4 | Research Operations Framework | CODE 7 |
| MATRIX 5 | Technical Research System | CODE 002 / CODE 2 |
| MATRIX 6 | Academic Research System | CODE 001 |
| MATRIX 7 | Theory Development, Knowledge Innovation and Discipline Formation System | CODE 5 |
| MATRIX 8 | Independent Global Knowledge, Research and Institutional Development System | Former CONTENT programme (historical) |
| MATRIX 9 | Curriculum Development and Educational Systems Research Matrix | None assigned |

## 2. Registered projects

| Project ID | Project | Repository path | System home / accountable system | Historical code | Collaboration / status |
|---|---|---|---|---|---|
| `MII-UG-MK-01` | Map and Image Interpretation | `projects/map-image-interpretation/` | MATRIX 9 system home; accountable project lead pending | None assigned to MATRIX 9 | MATRIX 2, 3, 6 and 8 may contribute within recorded mandates. Draft curriculum package; source/academic validation and institutional approval outstanding. |
| `PGII-SEKU-MK-001` | SEKU CGN 203 — Physical Geography II | `projects/physical-geography-ii/` | Joint governance recorded: MATRIX 3 and MATRIX 6; single accountable owner not designated | MATRIX 3: CODE 8; MATRIX 6: CODE 001 | MATRIX 2, 8, 4 and 5 have separate scoped roles. Expanded handbook v2 is draft/partially verified; not SEKU-approved. |
| `M3-AGG-UG-001` | Agricultural Geography | `systems/matrix-03/projects/agricultural-geography/` | MATRIX 3 | CODE 8 | MATRIX 8 / Team 3 production collaboration; MATRIX 2 and 6 potential benchmark reviewers; MATRIX 4/5 support only if authorised. Initial framework and unit dossiers are drafts; academic/institutional approval outstanding. |
| `M9-EAE-UG-001` | CGN 201 — East African Environment | `projects/cgn201-east-african-environment/` | MATRIX 9 / JK cross-UCS curriculum project (internal designation; constitutional adoption pending) | None assigned to MATRIX 9 | UCS-01–UCS-10 have scoped internal research allocations; MK research/verification support; MATRIX 3 and MATRIX 6 may contribute within separately authorised mandates. Chat-first intake; project framework on review branch; no university findings yet accepted or registered; no external university participation or approval claimed. |

## 3. Related research work packages and source assets

These entries are visible in Raid111 but are not represented as additional fully registered projects unless a project charter/owner is confirmed.

| Work package / asset ID | Title | Repository path | Relationship | Current status / open issue |
|---|---|---|---|---|
| `CGN103-MK-WP01` | CGN 103 — International University Source Verification and Curriculum Reconciliation | `projects/cgn103/research/CGN103-MK-WP01-deep-research-report.md` | Work package for the CGN 103 Fieldwork and Research Methodology in Geography project; MK coordination; MATRIX 2, 3, 6 and 8 retain separate roles | Research draft; evidence audit required. The claimed 25-university verification is not supported by the report's institution-level evidence. No single accountable MATRIX/project lead is assigned in the record. |
| `CGN103-MK-WP01-DELIVERABLE-001` | Deep research report | Same as above | Deliverable under CGN103-MK-WP01 | Draft only; source-by-source bibliography and all 25 university dossiers remain incomplete. |
| `PGII-S01` and related `PGII-S*` | SEKU CGN 203 source/evidence records | `projects/physical-geography-ii/registers/source-and-evidence-register.md` | Evidence register supporting PGII-SEKU-MK-001 | Institutional metadata recorded; complete PDF page-level audit and current course approval verification remain open. |
| `CGN-404` | SEKU Agricultural Geography 2019/2020 examination source and analysis | `projects/agricultural-geography/examinations/` and `systems/matrix-03/projects/agricultural-geography/assessment/` | Legacy/source-asset location associated with M3-AGG-UG-001 | Preserve both paths and provenance. Confirm canonical source copy and cross-link; do not move or deduplicate without file-level comparison. |

**External/cross-repository note:** TCT 102 Instructional Methods appears in the dated audit history as a ten-block research framework in the separate CODE 2 repository. No corresponding TCT 102 project directory or project ID was located in Raid111 during this pass. Do not register it as a Raid111 project or infer system ownership from the external repository location without inspecting its current source record.

## 4. Project ownership and collaboration rules

For each project, record:
- unique project ID and exact title;
- repository path and creation date;
- system home separately from accountable project lead;
- one accountable MATRIX or an explicit `UNCONFIRMED` value;
- current MATRIX identity and historical CODE provenance;
- participating systems and the scope of each contribution;
- project status, approval status, and verification status separately;
- source lineage, version, review date, and change history;
- any external institutional authority and evidence of approval.

If a project is genuinely joint and no single accountable owner has been appointed, record `joint` ownership and list the participating systems; do not invent a lead system. System home, research contribution, academic approval and project management are separate responsibilities.

## 5. Status vocabulary

- `proposed`: concept or change awaiting decision.
- `draft`: work product under preparation.
- `researched`: source gathering and analysis recorded; verification may remain incomplete.
- `partially_verified`: some claims/sources checked; gaps remain.
- `verified`: specified evidence has been checked against identified authoritative sources.
- `approved`: approval instrument and approving authority are recorded.
- `implemented`: approved design has been put into operation, with evidence.
- `deployed`: software/service is released to its target environment, with deployment evidence.
- `tested`: acceptance or test results are recorded against defined criteria.
- `operationally_accepted`: authorised owner has accepted the working system with evidence.

A GitHub merge or commit alone establishes repository history, not institutional approval, technical deployment, or operational acceptance.

## 6. Unresolved inventory items

1. Confirm the accountable project lead for MII-UG-MK-01.
2. Confirm whether PGII-SEKU-MK-001 should designate one accountable owner or remain jointly governed by MATRIX 3 and MATRIX 6.
3. Confirm the accountable owner and formal project ID, if any, for the CGN 103 project; keep CGN103-MK-WP01 as a work-package identifier until then.
4. Complete the 25-university source dossier and correct the SPH504/CGN103 examination-label discrepancy only after checking the original source image.
5. Compare the two CGN-404 source/analysis paths at file level and record a canonical reference without deleting either path.
6. Locate and inspect the TCT 102 source record in its separate CODE 2 repository before adding a cross-repository project reference.
7. Preserve all legacy IDs and paths; use an explicit migration crosswalk if an authorised rename is ever approved.

## 7. Change log

- 2026-12-14 — Version 1.2.0-draft: expanded the index to distinguish registered projects from linked research work packages and source assets; recorded unresolved ownership, source-verification and duplicate-path issues. No project IDs or directories were renamed.
