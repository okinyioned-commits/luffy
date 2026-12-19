# MK System Corrective-Action Register and Verification Test Plan

**Register ID:** MK-CAR-2026-12-17-001  
**Version:** 1.0-draft  
**Status:** Proposed; action owners and due dates require confirmation  
**Parent audit:** MK-FSA-2026-12-17-001

## 1. Control rules

- Stable action IDs; never reuse IDs.
- Drafting a document does not close an action; closure requires stated evidence and reviewer decision.
- Use verified roles only. If no owner is evidenced, record OWNER UNASSIGNED.
- Do not invent deadlines.
- Constitutional changes require applicable approval and preservation of prior versions.
- Technical testing cannot replace constitutional approval; constitutional approval cannot replace technical testing.

## 2. Corrective-action register

| Action | Priority | Deliverable | Closure test | Owner |
|---|---|---|---|---|
| MK-FSA-001 | Critical | OBEJOSEMATRIX classification decision | Constitution, MK-SYSTEM, allocation and master register agree | OWNER UNASSIGNED |
| MK-FSA-002 | Critical | REFERENCING SYSTEM admission verification | Source clause, decision, constitution, ratification and directory agree | OWNER UNASSIGNED |
| MK-FSA-003 | Critical | Authority/delegation matrix | Every power links to operative source and accountable role | OWNER UNASSIGNED |
| MK-FSA-004 | High | Current-control reconciliation | No unresolved contradictory current directory entries; history preserved | OWNER UNASSIGNED |
| MK-FSA-005 | High | MATRIX 1–8 primary evidence packs | Charters, divisions, versions and decisions authenticated | OWNER UNASSIGNED |
| MK-FSA-006 | High | Appointment/delegation registers | Authority, scope, term, restrictions and revocation complete | OWNER UNASSIGNED |
| MK-FSA-007 | High | Populated operational registers | Sample records trace intake to closeout | OWNER UNASSIGNED |
| MK-FSA-008 | High | Security/privacy baseline | Threat model, access review, secret scan and recovery test | OWNER UNASSIGNED |
| MK-FSA-009 | High | Representative workflow tests | Inputs, expected/actual results, defects and acceptance recorded | OWNER UNASSIGNED |
| MK-FSA-010 | High | JOSE/OBE service workflow | Request, investigation, accession, retrieval and custody audit evidenced | OWNER UNASSIGNED |
| MK-FSA-011 | High | Reference validation workflow | Valid, invalid, duplicate, corrected, retracted and inaccessible references tested | OWNER UNASSIGNED |
| MK-FSA-012 | High | Research handover verification | Exact path, version, PR/commit and content verified | OWNER UNASSIGNED |
| MK-FSA-013 | Moderate | Metric dictionary and baseline | Numerators, denominators, sampling, date and source documented | OWNER UNASSIGNED |
| MK-FSA-014 | Moderate | Status/supersession index | Draft/adopted/implemented/tested/accepted unambiguous | OWNER UNASSIGNED |
| MK-FSA-015 | Moderate | Cross-system interface agreement | Permissions, data scope, receiver acceptance and termination evidenced | OWNER UNASSIGNED |

## 3. Verification test catalogue

| Test | Procedure | Pass condition | Evidence |
|---|---|---|---|
| T-GOV-01 Directory | Compare Constitution, MK-SYSTEM, allocation register, master register and owner decisions | One current directory; differences formally resolved | Crosswalk and sign-off |
| T-GOV-02 Authority | Trace approvals/delegations to source clause and authenticated record | No role exceeds documented power | Authority matrix |
| T-GOV-03 Independence | Review external JK work for automatic MK command/access | No automatic command, access or approval relationship | Boundary review |
| T-REG-01 Code uniqueness | Search active/historical IDs and test retired-code handling | No active duplicate; retired IDs not reused | Register output |
| T-REG-02 Version control | Trace draft through approval, amendment and supersession | Full provenance; no silent overwrite | Version history |
| T-RES-01 Intake | Submit valid and incomplete requests | Valid request registers; incomplete is held with reason | Intake log |
| T-RES-02 Evidence | Sample claims and trace sources/methods | Material claims linked or limitation recorded | Claim-source audit |
| T-RES-03 Reproducibility | Re-run representative calculation/analysis | Results match stated tolerance or variance explained | Inputs, code, outputs |
| T-SEC-01 Secrets/privacy | Scan proposed changes and inspect data classification | No prohibited secrets/personal data | Scan/review report |
| T-SEC-02 Access | Test least privilege and revocation | Unauthorised access denied; revocation effective | Access test |
| T-ARC-01 Custody | Submit item and request accession | Custody recorded only after explicit receipt | Request, receipt, retrieval log |
| T-ARC-02 Recovery | Restore backup in controlled environment | Meets approved recovery objectives | Restore log |
| T-INT-01 Integration | Execute authorised interface transaction | Only approved data exchanged; receiver accepts | Interface log |
| T-OPS-01 Incident | Simulate failed handover or data error | Incident logged, escalated, contained and closed | Incident record |
| T-PERF-01 Metrics | Recalculate dashboard from raw test log | Numerator/denominator reproduce | Raw log/calculation |
| T-QA-01 Independent review | Reviewer checks output not authored by reviewer | Findings/conflicts recorded | Review record |

## 4. Status vocabulary

- OPEN — not started or no evidence.
- IN_PROGRESS — work underway.
- SUBMITTED_FOR_REVIEW — evidence supplied, decision pending.
- PASS / FAIL — test executed with result.
- BLOCKED — authority, dependency, access or safety barrier.
- NOT_TESTED — no execution evidence; not pass or fail.
- CLOSED_VERIFIED — closure evidence checked.
- REOPENED — new evidence or regression invalidates prior closure.

## 5. Dashboard formulas

- Action closure (%) = CLOSED_VERIFIED / actions due × 100.
- Test pass rate (%) = PASS / (PASS + FAIL) × 100.
- Test execution coverage (%) = (PASS + FAIL) / tests scheduled × 100.
- Evidence completeness (%) = verified evidence items / required evidence items × 100.

Report NOT MEASURED if denominator or execution log is missing. Exclude NOT_TESTED from pass rate but include it in execution-coverage denominator. Report blocked tests separately.

## 6. Review triggers

Re-screen after constitutional/directory amendment, admission/suspension/termination, new integration/data-sharing interface, security/privacy incident, major release/migration or material change in research methods/external obligations.

## 7. Closure record template

Action ID; evidence submitted; exact repository path/version; test and date; result; reviewer/authority; residual risk; closure decision; next review date.

An action must not be self-certified closed where independent review is required.
