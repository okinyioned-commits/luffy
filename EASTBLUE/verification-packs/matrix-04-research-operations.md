# MATRIX 4 — Research Operations Framework Verification Pack

**Pack ID:** EB-VP-M4-001  
**Historical record:** CODE-007 / CODE 7  
**Status:** Draft scoping instrument; controlled pilot evidence only

## 1. Documentary baseline

The MK allocation register maps MATRIX 4 to historical CODE 7. The local CODE-007 README describes a controlled mobilisation pilot and states that formal operational acceptance remains pending. Repository material describes working registers, evidence tracking, cross-code review logging and manual/assisted lifecycle activity. This does not establish production deployment, complete automation or independent end-to-end acceptance.

## 2. Scope and boundary

This pack focuses on research-operations control processes: controlled intake, governance and approval records, role/appointment records, evidence handling, review, corrective-action tracking and handover. The actual duty catalogue and powers must come from MATRIX 4's approved charter and delegations. This pack does not give MATRIX 4 or EASTBLUE new powers over other systems.

## 3. Proposed verification domains (not official duty IDs)

- **EB-M4-TD-01 — Intake and authorization:** verify that each work item has an owner, purpose, scope, authority, approval state, risk class and acceptance criteria before execution.
- **EB-M4-TD-02 — Role and segregation controls:** verify appointments/delegations are recorded and sensitive approval, implementation and independent review duties are appropriately separated.
- **EB-M4-TD-03 — Workflow lifecycle:** trace one item through intake, approval, assignment, execution, review, remediation, acceptance and closure without missing mandatory states.
- **EB-M4-TD-04 — Evidence and audit trail:** verify evidence references are stable, timestamped, attributable, versioned and retrievable by authorized users.
- **EB-M4-TD-05 — Corrective-action control:** verify findings have criteria, evidence, risk, accountable owner acceptance, due date, retest and competent closure.
- **EB-M4-TD-06 — Handover and continuity:** verify final packages, ownership, archive/retention and recovery of a record by a permitted recipient.

## 4. Suggested evidence set

Approved charter, adoption and appointment decisions; delegation matrix; process maps; pilot scope/approval; pilot transaction records; audit logs; access permissions; findings/action register; retest evidence; incident/exception records; handover receipts; independent pilot evaluation.

## 5. Proposed test cases

| Test | Method | Expected evidence / acceptance |
|---|---|---|
| M4-T01 | Synthetic work-item walkthrough | Missing authorization/owner/acceptance criteria prevents transition to an approved execution state |
| M4-T02 | Role-boundary tabletop or sandbox test | Unauthorized synthetic actor is denied approval/closure; authorized role actions are logged |
| M4-T03 | End-to-end synthetic lifecycle | Each stage has entry/exit criteria, responsible role, versioned evidence and complete history |
| M4-T04 | Corrective action/retest walkthrough | Finding cannot be closed from an implementer's assertion alone; independent result and competent decision recorded |
| M4-T05 | Handover/retrieval test | Authorized recipient can retrieve the correct final version and its provenance; unauthorized recipient is denied |

Run only on a MATRIX 4-approved sandbox or synthetic records. Production workflows and other MATRIX systems are excluded unless individually authorized.

## 6. Known gaps and corrective priorities

1. Recover and validate formal charter/adoption records, appointments and delegations.
2. Obtain pilot logs and test outcomes, not only procedure descriptions.
3. Establish independent pilot review and explicit exit criteria.
4. Validate automation, scheduled monitoring, integrations, archival handoff and security separately.
5. Do not present pilot-only work as production service or completed portfolio contribution.

## 7. Completion gate

MATRIX 4's authority approves the pilot/test scope, supplies evidence, validates the duty catalogue and accepts the independent results. **Current baseline: CONTROLLED PILOT DOCUMENTED; PRODUCTION ACCEPTANCE PENDING; RUNTIME UNKNOWN.**
