# MK-CIRP Controlled Audit Registers V1.0 — Review Pack

**Pack ID:** MK-CIRP-REG-PACK-001  
**Version:** 1.0  
**Status:** Proposed register designs; not yet approved for live operational use  
**Parent instruments:** MK-CIRP-DEC-001; Audit Manual V1.0 Review Draft  
**Repository:** RAID111 / `docs/MK/`

## 1. Purpose and use

This pack defines the proposed data fields and control rules for the central MK-CIRP audit records. The Audit Universe Register is maintained separately at `MK_CIRP_AUDIT_UNIVERSE_REGISTER_V1.0.md`. The tables below are blank templates: do not create fictitious audit activity, evidence, findings, approvals, owners or completion dates.

Use stable IDs and link records across registers. Each entry must identify its source, date, responsible person/role and status. Preserve originating MATRIX records in their own repository unless a documented and authorised evidence handover is made.

## 2. Audit Schedule and Notice Register

| Audit ID | Universe ID | MATRIX | Objective / scope reference | Criteria version | Planned start | Planned end | Notice ID / date | Access approval reference | Audit lead (confirmed) | Schedule status | Report ID |
|---|---|---|---|---|---|---|---|---|---|---|---|

Permitted schedule statuses: Proposed; Awaiting approval; Scheduled; Notice issued; In progress; Paused; Report in factual review; Report issued; Follow-up; Closed administratively. Administrative closure does not mean all findings are closed.

## 3. Evidence and Source Register

| Evidence ID | Audit ID | MATRIX/source system | Evidence title / description | Originating owner | Version / publication date | Source path / URI | Collected date | Collected by | Classification | Integrity/hash reference | Finding link | Limitations / notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

Suggested classification: Public; Internal; Confidential; Restricted. Classification must follow the applicable approved information-handling policy. Do not store passwords, tokens, private keys or unnecessary personal data in GitHub. For restricted material, store a reference and approved secure location rather than the material itself.

## 4. Findings and Risk Register

| Finding ID | Audit ID | MATRIX | Category | Finding title | Criterion reference | Condition summary | Evidence IDs | Cause status | Impact | Likelihood | Severity | Confidence / limitations | Audited-system response status | Report reference | Current disposition |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Permitted severity: Critical; High; Moderate; Low; Observation.  
Permitted cause status: Evidenced; Partly evidenced; Undetermined.  
Permitted disposition: Draft; Factual review; Final; Referred; Superseded by approved correction; Withdrawn with reason.  
Do not treat “not evidenced” as proof of non-compliance.

## 5. Corrective Action Register

| Action ID | Finding ID | Audit ID | Recommended action | Competent approval reference | Approved action wording | Accountable owner (confirmed) | Due date | Dependencies / resources | Required evidence | Implementation status | Escalation reference |
|---|---|---|---|---|---|---|---|---|---|---|---|

Permitted statuses: Proposed; Awaiting approval; Approved; In progress; Implemented—not verified; Verified closed; Partially implemented; Rejected by competent authority; Accepted residual risk; Overdue. A recommendation must not be represented as an approved action.

## 6. Approval and Change-Control Register

| Change ID | Related audit / finding / action | Instrument or system affected | Proposed change | Change class | Risk / impact assessment | Required authority | Decision reference | Decision date | Decision | Implementer authorised | Implementation reference | Verification reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

Change classes: Editorial/documentary; Procedural; Structural/mandate; Constitutional; Technical/configuration; Production/data.  
Permitted decisions: Pending; Approved; Approved with conditions; Rejected; Deferred; Withdrawn. Approval must be evidenced by the competent authority. Constitutional or approved-instrument amendments must follow their formal amendment route.

## 7. Verification and Closure Register

| Verification ID | Finding ID | Action ID | Approved action reference | Acceptance criteria | Evidence examined | Verification method | Verifier / role | Independence declaration | Verification date | Result | Residual risk | Closure approval reference | Next review |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Permitted results: Not started; In progress; Implemented—not verified; Verified closed; Partially implemented; Not effective—reopen; Rejected by competent authority; Accepted residual risk. Record the basis for every closure.

## 8. Audit Decision and Exception Log

| Record ID | Date | Audit ID | Decision / exception | Authority / decision-maker | Evidence or rationale | Conditions / expiry | Related register IDs | Follow-up owner | Status |
|---|---|---|---|---|---|---|---|---|---|

Use this log for scope changes, access decisions, pauses, urgent escalations, approved deviations, appeals outcomes and other material audit decisions. It is not a substitute for the formal decision instrument where one is required.

## 9. Common data and control rules

- **Stable identifiers:** AU-M1…AU-M9; audit IDs `MK-CIRP-AUD-YYYY-NNN`; evidence IDs `MK-CIRP-EVD-YYYY-NNN`; findings `MK-CIRP-FND-YYYY-NNN`; actions `MK-CIRP-ACT-YYYY-NNN`; changes `MK-CIRP-CHG-YYYY-NNN`; verifications `MK-CIRP-VER-YYYY-NNN`.
- **No reuse:** never recycle an ID, including when an entry is withdrawn or superseded.
- **Dates:** ISO 8601 format (YYYY-MM-DD); include timezone for timestamps where material.
- **Provenance:** every evidence record identifies originating system, owner, version/date and retrieval/receipt date.
- **Status discipline:** distinguish proposed, approved, implemented, tested, deployed and verified.
- **Access:** record the authority and scope for access; audit initiation does not imply unrestricted access.
- **Versioning:** preserve prior register versions and record every material update.
- **Review:** reconcile linked IDs and check missing mandatory fields before issuing reports or closing actions.
- **Retention:** apply the approved MK retention and confidentiality policy when adopted; until then, do not invent a retention period.
- **Repository:** central cross-MATRIX audit metadata and non-sensitive assurance records belong in RAID111. Originating system records remain in their authoritative workspaces.
- **Human accountability:** AI-assisted extraction or classification must be checked by an accountable human reviewer.

## 10. Approval and activation gates

Before these designs become live controlled registers, the competent MK authority must approve:
1. Register ownership, stewardship and separation of duties.
2. Access classifications, permissions and secure handling of restricted evidence.
3. Retention, backup, recovery and audit-log requirements.
4. Mandatory fields, status vocabulary and identifier allocation rules.
5. Review and authorisation of register changes.
6. The secure operating location for sensitive evidence (not public Git source control).

Until then, these files are templates and data definitions only. No live audit case should be inferred from an empty template.

## 11. Change log

| Version | Date | Change | Approval status |
|---|---|---|---|
| 1.0 | 16 Dec 2026 | Initial register pack and field definitions | Review / operational approval pending |
