# EASTBLUE — RAID111 Code Inventory Baseline

**Document ID:** EB-INV-RAID111-001  
**Version:** 0.1.0-draft  
**Evidence cut-off:** 17 December 2026  
**Source branch:** `main` at tree SHA `787230d862ca4eacdb5426b886f547cfa954cd3b`  
**Scope:** Repository-level baseline for `obedokinyi168-lgtm/Raid111`; not an account-wide or live-runtime audit  
**Status:** Initial desk review; owner/system validation and operational testing pending

## 1. Inventory method and limitations

The recursive Git tree was inspected. It returned 540 entries: 381 files and 159 directories, with no truncation. Dedicated code identity records were located for CODE-001, CODE-002 and CODE-004 through CODE-008; CODE-003 is held under `archive/CODE-003` as terminated historical read-only material. Current MK identity is MATRIX 1–8; former CODE identifiers are historical lineage, not additional current MATRIX memberships.

This is a documentary baseline only. The Git tree and markdown records do not prove a process is running, a service is deployed, a code has passed current tests, or a project has accepted its output. No runtime credentials or production environment access were used. No production changes or code execution tests were performed.

## 2. Code-by-code preliminary status

| Historical code | Current identity / matrix | Documentary lifecycle position | Runtime status | Duty status | Project contribution | Initial limitations / required action |
|---|---|---|---|---|---|---|
| CODE-001 | MATRIX 6 — Academic Research System | Version 6 lineage and Sections 1–52 recorded; implementation Release 0.5 under review, not final acceptance | UNKNOWN — no runtime evidence | NOT TESTED — authoritative full charter and section/division register incomplete | Repository contains academic research projects and evidence records; accepted contribution not independently demonstrated | Recover original charter and complete authoritative division/section register; reconcile Version 6 and Release 0.5; define and test duties |
| CODE-002 | MATRIX 5 — Technical Research System | Version 8.0 and Sections 79–118 documented as advanced development framework; not proof of deployment or qualification | UNKNOWN — no deployment/heartbeat evidence | NOT TESTED — technical scope documented, operational tests absent in reviewed profile | Technical research and project records exist; operational service contribution not verified | Resolve Section 78 label discrepancy and Section 43 attribution; recover authoritative divisions; validate software, security, laboratory, permissions and test evidence |
| CODE-003 | Terminated historical system | TERMINATED; read-only archive | NOT APPLICABLE | NOT APPLICABLE | Historical records only | Preserve read-only; do not reactivate or reassign without explicit competent new decision |
| CODE-004 | MATRIX 2 — Global University Academic Investigation Program | Version 1.1 architecture recorded as adopted; Version 1.2 methodology remains draft; full primary charter/division register not recovered | UNKNOWN | NOT TESTED | University-investigation repository material exists; accepted project deliverables not independently tested | Recover primary charter, twelve-division register and V1.2 adoption evidence; verify institution records against primary sources |
| CODE-005 | MATRIX 7 — Theory Development, Knowledge Innovation and Discipline Formation | Name/domain and 15-division count recorded; primary charter and detailed register not authenticated in reviewed baseline | UNKNOWN | NOT TESTED | No accepted contribution evidence established in this desk review | Recover charter, adoption decision, exact division register, source inventory and version history; do not invent division titles |
| CODE-006 | MATRIX 1 — Business, Economics, Finance and Digital Economy Research System | Name/domain and 20-division count recorded; primary charter and detailed register not authenticated | UNKNOWN | NOT TESTED | No accepted contribution evidence established in this desk review | Resolve conflicting local record: `systems/CODE-006/README.md` calls matrix placement unallocated, while MK allocation register maps CODE 6 to MATRIX 1; reconcile without silently rewriting lineage; recover charter/register |
| CODE-007 | MATRIX 4 — Research Operations Framework | Controlled mobilisation pilot; production and formal operational acceptance expressly pending | UNKNOWN for production; controlled pilot activity documented | PARTIALLY EVIDENCED — pilot workflows/records described as activated, but not independently retested in this audit | Pilot records include working registers, evidence tracking, cross-code review logging and manual/assisted lifecycle; acceptance not proven | Formal adoption, appointments, delegations, automated ingestion, integrations, full-text review, scheduled monitoring, end-to-end archival handoff and independent pilot acceptance remain outstanding |
| CODE-008 | MATRIX 3 — Geographical Research System | Identity/domain recorded; constitution remains draft for ratification in reviewed README; source directory compiled | UNKNOWN | NOT TESTED | Geography and map/image research materials exist; accepted system-level contribution not independently verified | Ratify constitution through competent MATRIX 3 process; verify source directory and datasets; recover complete division/operating registers and test research workflow |

**Important distinction:** MATRIX 8 is a current MK constituent system with ratified Constitution V1.0 and 20 divisions; it is not a current CODE-009. Its historical provenance is the former CONTENT programme. Its implementation register must be inspected separately before operational status is assigned.

## 3. Preliminary project and contribution map

These are repository evidence locations and plausible system/project relationships, not proof of accepted delivery or active runtime contribution.

| System | Repository project/evidence areas found | Contribution evidence currently supportable |
|---|---|---|
| MATRIX 1 / CODE-006 | MATRIX 1 workspace and portfolio allocation records | Mandate and workspace recorded; accepted project outputs not established by this review |
| MATRIX 2 / CODE-004 | Global university investigation workspace; collaboration with MATRIX 6 | Research scope and workspace recorded; accepted handovers require project-specific receipts |
| MATRIX 3 / CODE-008 | Map and image interpretation, geographical research and natural-resources project materials | Geographical content exists; system ownership, validation and accepted contribution require traceable project records |
| MATRIX 4 / CODE-007 | Implementation and operational-control records; MK implementation programme | Controlled-pilot activities documented; no full production acceptance |
| MATRIX 5 / CODE-002 | Technical research, AI/technology and CGN302-related repository areas | Technical frameworks and research artefacts exist; deployment and tested technical service are not evidenced |
| MATRIX 6 / CODE-001 | CGN201 East African Environment, CGN103 and academic research records | Academic research outputs are present; project acceptance and code-level duty traceability require verification |
| MATRIX 7 / CODE-005 | Theory/knowledge innovation mandate and collaboration with MATRIX 1 | Mandate recorded; no accepted deliverable attribution established in this review |
| MATRIX 8 / former CONTENT | Global knowledge, institutional development and content records | Constitution and repository workspace recorded; implementation and accepted contribution require review |

For every project, the next audit must add a project ID, project authority, assigned code/version, approved role, expected deliverable, receiving component, acceptance criteria, acceptance record, contribution period and dependency impact.

## 4. Cross-cutting findings

### EB-FND-RAID-001 — Documentary status is not runtime status
**Severity:** High for portfolio reporting integrity.  
The repository contains extensive design and implementation records but no consolidated live telemetry evidence for the code portfolio.  
**Action:** Maintain runtime status as UNKNOWN until authorised health-check/heartbeat or execution evidence is supplied. Add monitoring evidence per code and environment.

### EB-FND-RAID-002 — Duty specifications and test evidence are incomplete
**Severity:** High.  
Code profiles describe broad mandates but do not consistently provide duty-by-duty acceptance criteria and current test results.  
**Action:** Obtain approved duty catalogues from each competent system authority, create reproducible test cases, record results and independent retests.

### EB-FND-RAID-003 — Code 006 allocation contradiction
**Severity:** Moderate.  
The CODE-006 local README says unallocated independent system; the current MK allocation register and MATRIX 1 README identify CODE 6 as MATRIX 1 historical lineage.  
**Action:** Refer to MATRIX 1 and competent MK records authority for reconciliation; preserve the conflicting source history until an authorized correction is recorded.

### EB-FND-RAID-004 — Primary authority and division registers are missing or incomplete
**Severity:** High for CODE-001, CODE-004, CODE-005, CODE-006 and CODE-008.  
**Action:** Recover source instruments and formal decisions; classify every division as proposed, approved, implemented, tested and operationally accepted separately.

### EB-FND-RAID-005 — CODE-007 remains pilot-only
**Severity:** High if represented as production.  
**Action:** Complete charter/adoption, appointments/delegations, integration and end-to-end tests, security review and independent acceptance before production claims.

### EB-FND-RAID-006 — MATRIX 8 status requires separate implementation review
**Severity:** Moderate.  
MATRIX 8 ratification is documented, but the system README expressly separates constitutional ratification from database deployment, appointments, integrations, testing, backup/recovery and operational acceptance.  
**Action:** Inspect MATRIX 8 implementation-status register and supporting evidence before assigning operational status.

### EB-FND-RAID-007 — Independent JK boundary
**Severity:** Governance safeguard / scope limitation.  
JK is independent of MK and not an MK constituent. Its canonical repository is outside this Raid111 tree.  
**Action:** Do not inspect restricted JK content, assign JK status, or claim JK contribution without a voluntary, specific, documented authorization from JK. Its absence from this inventory is intentional.

### EB-FND-RAID-008 — OBEJOSEMATRIX boundary
OBEJOSEMATRIX is also independent. Raid111 contains references and interface records, not authority to inspect its private records or certify its operations. Any service assessment requires a scoped request and permission.

## 5. Required next audit sequence

1. Validate this historical-code crosswalk with each MATRIX authority.
2. Inspect MATRIX 8 implementation-status register and evidence.
3. Recover and reconcile missing charters and division registers for CODE-001/004/005/006/008.
4. Obtain CODE-007 pilot logs, test results, integration and acceptance evidence.
5. Build approved duty catalogues and measurable tests for each code.
6. Build project-by-project assignment and accepted-deliverable maps.
7. Run authorized runtime checks in the appropriate environments.
8. Independently retest corrective actions and publish a timestamped status dashboard.

## 6. Audit conclusion

The Raid111 repository provides substantial documentary identity, governance, project and implementation evidence. It does **not** currently provide enough evidence to certify the entire code portfolio as active, fully functional or fulfilling all duties. CODE-007 has a documented controlled pilot; CODE-003 is terminated; several other codes have documented identities and research frameworks but lack complete operational acceptance evidence. All remaining runtime and duty statuses must remain UNKNOWN / NOT TESTED until verified.

This baseline is a preliminary EASTBLUE desk audit. It is not a constitutional decision, production acceptance, or authorization to modify any constituent or independent system.
