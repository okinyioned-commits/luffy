# EASTBLUE System Admission, Coordination and Supervision Procedure

**Procedure ID:** EB-PROC-AUTH-001  
**Version:** 1.0.0  
**Authority:** EB-GOV-CSA-001 v1.1.0  
**Status:** Implemented as a documentary workflow; operational enforcement is subject to testing and acceptance.

## 1. Purpose and authority

This procedure implements East Blue's Luffy mandate as Governor, Master Coordinator, Supervisor, and Core System Authorizer. It governs proposals to admit, classify, integrate, release, suspend, or retire systems within Luffy.

It does not import another system's constitution or grant access to external repositories, credentials, data, or production environments.

## 2. Mandatory lifecycle

1. **Register proposal:** assign a unique request ID; record system name, canonical repository, source owner, custodian, purpose, requested Luffy class, source authority, dependencies, data types, interfaces, and requested access.
2. **Provenance and authority review:** verify source references and determine whether the proposer has authority to offer the system for Luffy integration. Missing or conflicting authority evidence results in HOLD.
3. **Technical and risk review:** document architecture, dependencies, security/privacy assessment, test evidence, operational support, backup, failure handling, and rollback.
4. **Coordination plan:** East Blue records milestones, dependencies, named accountable custodians, integration sequence, communication and escalation route.
5. **Decision:** East Blue records APPROVE, CONDITIONAL, DEFER, REJECT, or HOLD with scope, rationale, conditions, evidence, decision ID, approving authority, and review date.
6. **Controlled implementation:** only authorized repository actors implement approved changes through reviewed commits or pull requests. A decision does not itself grant GitHub permissions.
7. **Supervision:** East Blue tracks conditions, tests, corrective actions, deadlines, exceptions, and evidence. Unmet conditions block release/acceptance.
8. **Verification and acceptance:** record test results, commit references, reviewer, outstanding risks, rollback readiness, and explicit acceptance decision.
9. **Periodic review:** review at least on material change, incident, ownership change, expiry, or scheduled review date.

## 3. Decision meanings

- **APPROVE:** the precisely stated Luffy scope may proceed, subject to listed conditions.
- **CONDITIONAL:** only listed preparatory or limited actions may proceed; conditions must be closed before full integration or release.
- **DEFER:** decision postponed pending specified evidence or review.
- **REJECT:** request declined; reasons and any resubmission requirements recorded.
- **HOLD:** pause because authority, provenance, safety, security, or conflict is unresolved.
- **SUSPEND:** previously granted Luffy authorization paused pending investigation or remediation.
- **REVOKE:** Luffy authorization withdrawn through a recorded decision.

No state may be inferred from repository presence, a migration commit, a README, or a passing static check.

## 4. Minimum decision record

Every decision must include:
- request and decision IDs;
- system and canonical source/repository;
- requested and approved scope;
- source authority and evidence;
- accountable custodian and proposer;
- review participants and dates;
- risk, security, privacy, dependency and test evidence;
- decision, rationale, conditions, exclusions and expiry/review date;
- implementation commit(s), verification evidence and rollback plan;
- approving authority and any required source-owner co-approval.

Use the template at `EASTBLUE/governance/templates/system-authorization-decision-template.md`.

## 5. Coordination and supervision duties

East Blue maintains a single portfolio view and assigns no system mandate to a system merely because it appears in Luffy. Each system retains its own identity and reserved powers. East Blue may coordinate shared work and supervise Luffy requirements, but source-system constitutional decisions remain with the relevant source authority.

The supervisor records nonconformities with severity, owner, due date, corrective action, retest evidence, and closure decision. Critical unresolved authority, security, privacy, or data-integrity risks block integration and release.

## 6. Separation of duties and transparency

Where practical, the proposer must not be the sole reviewer and approver of a high-impact change. Record conflicts of interest and compensating review. Preserve immutable commit references and prior decisions. Never backdate approvals or describe unperformed checks as complete.

## 7. Automation boundary

The repository workflow `.github/workflows/eastblue-governance.yml` runs a read-only documentary validator on relevant pull requests, pushes to main, and manual dispatch. It does not approve systems, authenticate authority, grant permissions, deploy software, or establish operational readiness. A passing run is evidence only of the validator's stated checks.

## 8. Status and acceptance gates

This procedure is published as the controlled documentary process. Operational acceptance requires a successful GitHub Actions run, review of the workflow and validator, assignment of accountable East Blue custodians, and approval recorded in the decision register. Until those gates are met, describe enforcement as **partially implemented / pending operational acceptance**.
