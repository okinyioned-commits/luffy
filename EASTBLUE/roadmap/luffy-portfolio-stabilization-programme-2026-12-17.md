# East Blue-Only Luffy Operating Programme

**Programme ID:** EB-PLAN-LUFFY-EASTBLUE-ONLY-001  
**Version:** 2.0.0  
**Date:** 17 December 2026  
**Authority:** East Blue — Luffy-local governance and coordination  
**Status:** Portfolio scope reset completed; East Blue implementation and operational acceptance remain in progress.

## 1. Scope reset

Luffy is now configured as an East Blue-only repository. The current working tree retains:
- `EASTBLUE/` governance, architecture, audits, procedures, registers, roadmap and verification packs;
- `.github/workflows/eastblue-governance.yml`;
- `scripts/validate_eastblue_registers.py`;
- `EASTBLUE-support/` validation support materials;
- root `LICENSE`.

The JK, MJ, MK-CIRP, bot-program and Curriculum workspace packages, plus the root README, were removed from the current working tree. Their canonical external repositories were not modified. Historical East Blue audit records are retained as records, not as active constituent systems.

## 2. Authority

East Blue is the sole system retained in Luffy and exercises authority only over this repository and Luffy-local work. It does not acquire powers over independent external systems, their constitutions, owners or repositories.

## 3. East Blue completion workstreams

### WS1 — Governance and custodianship
Complete custodian and alternate assignments, decision procedures, exception handling, review cadence, conflict declarations and escalation paths. Record every approval and delegation.

### WS2 — Repository security
The repository is public and `main` was reported unprotected at the last check. The repository owner must review visibility, branch protection, required checks, review rules, permissions, secret scanning and public-release rights. No settings or visibility changes are made by this programme without explicit owner approval.

### WS3 — Validation and quality assurance
Keep the root workflow as the canonical documentary validator. Test the validator against positive and negative fixtures, record workflow runs, and make clear that a register validation pass is not a runtime or operational acceptance test.

### WS4 — Registers and audit records
Maintain accurate repository inventory, authorization register, risk register, corrective-action register, implementation status and audit trail. Ensure every record has an owner, status, evidence and review date.

### WS5 — Continuity and release
Document backup and restore, release tagging, change review, rollback, incident handling and recovery responsibilities. Conduct and record a restore test.

### WS6 — Operational acceptance
Complete an independent review of the governance system itself. Operational acceptance requires explicit repository-owner approval, evidence of working controls, successful validation, a recovery test, resolved critical findings and a recorded effective date.

## 4. Acceptance gates

| Gate | Requirement | Evidence |
|---|---|---|
| G0 | East Blue-only scope verified | Recursive tree and inventory |
| G1 | Authority and custodianship established | Charter, appointments and delegation records |
| G2 | Repository controls established | Branch rules, permissions and security review |
| G3 | Governance processes tested | Validation runs and sampled decision records |
| G4 | Continuity tested | Backup and restore evidence |
| G5 | Independent assurance completed | Assurance report and closed critical findings |
| G6 | Operational acceptance | Explicit owner decision with scope and effective date |

## 5. Status rule

East Blue is the sole system in Luffy, but “sole system retained” does not mean “fully operational.” The system remains in controlled implementation until all applicable gates pass. No Git commit or successful document validator alone constitutes operational acceptance.
