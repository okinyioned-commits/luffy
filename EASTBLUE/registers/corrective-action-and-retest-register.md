# EASTBLUE — Corrective Action and Independent Retest Register

**Document ID:** EB-CAR-001  
**Version:** 0.1.0-draft  
**Status:** Proposed action baseline derived from initial Raid111 documentary audit  
**Authority:** Recommendations only; accountable systems must approve actions within their own mandates

## 1. Control rules

This register translates audit findings into traceable actions. It does not assign staff, impose deadlines, authorize access, change system constitutions or approve production modifications. The competent system authority must accept, amend, reject or defer each action and identify its accountable role. Due dates remain **TBD — owner decision required**.

Priority meanings: **P1** blocks reliable status/acceptance claims or creates a material governance/security risk; **P2** material quality/implementation gap; **P3** improvement or housekeeping.

## 2. Corrective actions

| Action ID | Finding / affected area | Priority | Proposed correction | Accountable authority (to confirm) | Completion evidence / retest |
|---|---|---|---|---|---|
| EB-ACT-001 | EB-FND-RAID-001; all codes | P1 | Establish per-code runtime evidence source, environment, heartbeat/health-check definition, observation window and timestamp. Until then retain runtime UNKNOWN. | Each respective MATRIX authority; EASTBLUE maintains portfolio view | Authorized health-check log, timestamp, environment, reviewer, failed-state handling; independent repeat check |
| EB-ACT-002 | EB-FND-RAID-002; all codes | P1 | Approve duty catalogue per code with measurable inputs, outputs, acceptance criteria, exclusions, dependencies and failure modes. | Each respective MATRIX authority | Approved duty baseline plus traceable test case for each mandatory duty |
| EB-ACT-003 | EB-FND-RAID-003; CODE-006 / MATRIX 1 | P2 | Reconcile local CODE-006 README with current matrix allocation register; preserve history and issue an authorized correction/crosswalk. | MATRIX 1 competent authority and MK records authority | Signed/recorded decision, updated canonical crosswalk, source history preserved |
| EB-ACT-004 | EB-FND-RAID-004; CODE-001/004/005/006/008 | P1 | Recover primary constitutions/charters, ratification/adoption decisions and exact division/section registers. | Each respective MATRIX authority | Canonical primary instruments, checksum/version, clause-to-register reconciliation, authority validation |
| EB-ACT-005 | EB-FND-RAID-005; MATRIX 4 / CODE-007 | P1 | Complete pilot evidence pack, approved mandate/appointments/delegations, integration controls, end-to-end workflow tests and independent operational acceptance. | MATRIX 4 competent authority | Pilot scope/logs, test results, closed critical defects, security review and signed acceptance decision |
| EB-ACT-006 | EB-FND-RAID-006; MATRIX 8 | P2 | Execute EB-M8-ASSURE-001; preserve exact constitutional source and verify appointments, divisions, 15 registers, infrastructure, security, migration, backup and recovery. | MATRIX 8 competent authority | Clause/schedule crosswalk, appointment/division evidence, 15 register test reports, deployment/security/restore evidence, acceptance decision |
| EB-ACT-007 | EB-FND-RAID-003; allocation and portfolio records | P2 | Reconcile duplicate legacy paths and current/historical code labels without destructive rename or deletion. | Relevant MATRIX authority and MK records custodian | Path-to-path comparison, content hashes, lineage map and approved canonical-pointer decision |
| EB-ACT-008 | Project contribution evidence | P1 | For every active project, record project ID, authority, code/version, scoped role, deliverable, receiving system, acceptance criteria and handover receipt. | Project-owning system and participating systems | Completed project contribution register with accepted output evidence; sample-based independent retest |
| EB-ACT-009 | CGN 201 / M9-EAE-UG-001 | P1 | Apply chat-first submission gates; verify each claim/source; keep supplied 2019/2020 exam coverage separate from current official syllabus; record internal JK review separately from SEKU approval. | JK / MATRIX 9 within its governance; repository owner for merge | Intake IDs, claim/source matrix, acceptance/return decision, review PR and external approval evidence if ever obtained |
| EB-ACT-010 | CGN 302 source reconciliation | P2 | Compare source DOCX/PDF versions page-by-page and by checksum; map all source sections, questions, references and practical files to current teaching edition. | Competent project/system owner to confirm | Canonical manifest, checksums, page mapping, gap closure report, independent academic review |
| EB-ACT-011 | CGN 103 research report | P1 | Suspend unsupported 25-university verification claim; complete institution-by-institution source dossiers and resolve examination-label discrepancy against original image. | MK project coordinator and designated accountable project lead (currently unconfirmed) | Tenable institution-level source evidence, corrected report and independent claim audit |
| EB-ACT-012 | PGII-SEKU-MK-001 | P2 | Complete PDF page audit, current SEKU course/programme check, practical/fieldwork validation and record the accountable project ownership arrangement. | MATRIX 3 and MATRIX 6; accountable lead designation remains open | Page-level source register, course verification, fieldwork QA, decision on joint/accountable ownership |
| EB-ACT-013 | M3-AGG-UG-001 | P2 | Complete unit dossiers, evidence baseline, practical workbook, assessment bank and academic QA; maintain draft/not approved status until institutional decision. | MATRIX 3 project authority | Completed deliverable register, claim-level citations, peer review, formal institutional decision if applicable |
| EB-ACT-014 | JK and OBEJOSEMATRIX independence | P1 safeguard | Maintain explicit exclusion from unauthorized audits; any future interface requires specific scope, permission, access basis and handover receipt. | JK / OBEJOSEMATRIX independently; requesting system for its own access request | Written scoped authorization and access log, or confirmation that no access occurred |
| EB-ACT-015 | Status/dashboard integrity | P1 | Display lifecycle, runtime, duty performance and project contribution separately; include evidence timestamp, observation window, reviewer, confidence and limitations. | EASTBLUE dashboard custodian; status source validated by each system | Reproducible status calculation and sample audit trail; no unsupported ACTIVE — VERIFIED labels |

## 3. Retest record template

| Field | Required entry |
|---|---|
| Action ID | EB-ACT-### |
| Competent approving authority | System/project authority and decision reference |
| Implementer | Authorized role |
| Approved scope/environment | Exact target, version and test window |
| Evidence submitted | Paths, logs, test output, hashes and dates |
| Acceptance criteria | Exact criteria and source |
| Retest performed by | Reviewer independent of implementer |
| Result | PASS / PARTIAL / FAIL / NOT TESTED |
| Defects and residual risks | IDs, severity and mitigation |
| Closure decision | Authority and date; otherwise OPEN |
| Next review | Owner-approved date |

## 4. Closure rule

An action is not closed because a file was edited, a commit was created, a workflow succeeded, or the implementer reported completion. Closure requires the defined evidence, independent retest where applicable, and the competent authority's recorded decision. EASTBLUE may mark an action **evidence submitted — awaiting owner validation**, but must not mark it closed on behalf of the affected system.

## 5. Initial status

All actions above are proposed from the repository desk review. No due dates, personnel, runtime tests, production changes or owner approvals are asserted by this register.
