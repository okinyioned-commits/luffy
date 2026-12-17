# East Blue Operating Controls and Custodian Register

**Register ID:** EB-GOV-OPS-001  
**Version:** 1.0.0-proposed-operational-control  
**Date:** 17 December 2026  
**Authority:** EB-GOV-CSA-001 v1.1.0, within the Luffy repository environment  
**Status:** Control baseline recorded; named appointments and repository-enforced controls remain evidence-gated.

## 1. Scope and authority boundary

East Blue is Governor, Master Coordinator, Supervisor and Core System Authorizer for the Luffy environment under EB-GOV-CSA-001 v1.1.0. This authority governs Luffy-local admission, classification, coordination, supervision, shared interfaces and release acceptance. It does not transfer ownership of external repositories, amend an independent system's constitution, or create access rights in another account.

RAID111 remains the source of record for MK-CIRP and the original East Blue package. JK and MJ remain independent systems with their own constitutional instruments and canonical repositories. The Luffy copy of any external package is documentary or working material unless East Blue records a specific, scoped admission decision and the source authority has provided any required consent.

## 2. Custodian and role register

A role definition is not proof of appointment. No person's name, GitHub login, acceptance, term or delegated authority is inferred by this register.

| Role | Required responsibility | Appointment status | Minimum evidence to activate |
|---|---|---|---|
| East Blue Governor | Exercise Luffy-local governing authority and approve policy/authorization decisions | Office assigned to East Blue by EB-GOV-CSA-001; natural-person custodian not evidenced | Signed appointment or owner-confirmed designation, scope, term and acceptance |
| Master Coordinator | Maintain system plan, dependencies, milestones, interface schedule and escalation | Function established; named custodian not evidenced | Appointment, delegated limits and current coordination register |
| Supervisor | Monitor compliance, readiness, corrective actions and acceptance gates | Function established; named custodian not evidenced | Appointment, review scope, independence/conflict declaration |
| Core System Authorizer | Decide Luffy admission, core designation and shared integration proposals | Office assigned to East Blue; named decision operator not evidenced | Authority record, decision ID, quorum/approval rule and audit trail |
| Repository Custodian | Maintain Luffy repository settings, branch rules, access and recovery controls | Not evidenced | Named GitHub principal/team, permission level, recovery contact and review date |
| Records Custodian | Maintain registers, evidence links, decision records and retention | Not evidenced | Appointment and records-handling delegation |
| Independent Assurance Reviewer | Independently assess material controls and verify corrective-action closure | Not evidenced | Reviewer identity, competence, conflict check and independent report |

**Appointment rule:** Until appointment evidence is recorded, the functions remain defined but unstaffed for assurance purposes. Do not invent custodians or treat the connected repository owner as a formally appointed auditor.

## 3. Decision procedure

Every material Luffy governance decision must follow this sequence:

1. **Register:** assign a unique decision ID; identify requester, system, requested action, scope and urgency.
2. **Establish authority:** cite the controlling Luffy instrument and identify any source-system decision or consent required.
3. **Evidence:** attach canonical repository, branch, path, commit/blob SHA, source owner, provenance, content inventory and known limitations.
4. **Classify:** distinguish admission, core designation, integration, migration, access, release, suspension or archival preservation.
5. **Assess:** record architecture, dependencies, data flows, rights, security, privacy, testing, rollback and operational impacts.
6. **Review:** obtain a conflict-free review; the author or implementer must not independently approve or close their own work.
7. **Decide:** record APPROVE, APPROVE WITH CONDITIONS, DEFER, REJECT or HOLD; state reasons, conditions, accountable role and review trigger.
8. **Implement:** execute only the approved scope on a controlled branch; preserve source history and do not overwrite an external canonical repository.
9. **Verify:** record test results and independent evidence; distinguish implemented from tested, verified and accepted.
10. **Close:** record residual risks, rollback location, final commit/PR, reviewer and closure date.

No decision may silently change an external constitution, source repository ownership, system mandate or reserved power.

## 4. Access-control baseline

Apply least privilege and purpose limitation:

- Repository read access is the default for reviewers who do not need to change content.
- Write access is limited to named maintainers with an approved duty.
- Administration, branch-rule changes, secrets, Actions settings and repository transfer are restricted to the repository owner or explicitly delegated administrators.
- Do not place passwords, tokens, private keys, personal records, confidential audit evidence or subscription credentials in repository files, issues or workflow logs.
- Use separate test data and non-production environments for validation.
- Review collaborator and team access at least quarterly and after role changes; record the review outcome.
- External-system access requires a separate documented permission from that system's competent authority. Luffy admission is not an access grant to the source repository.
- Preserve access and decision logs; report suspected unauthorized access through the repository owner's security process.

**Observed limitation:** The connected GitHub integration confirms administrative repository permission for the linked Luffy account, but this inspection did not establish the complete collaborator list, individual human custodians, or effective permission assignments for every principal. Those remain NOT VERIFIED.

## 5. Branch and change protection baseline

Required protection for `main`:

- Require pull requests for all changes; prohibit direct pushes except a documented emergency process.
- Require at least one approval from a reviewer other than the author; require CODEOWNERS review for governance, authorization and audit-control paths once named custodians are appointed.
- Require the East Blue governance validation workflow to pass before merge.
- Dismiss stale approvals after new commits; require conversation resolution.
- Block force pushes and branch deletion.
- Restrict bypass to a documented emergency administrator set; log every bypass and conduct retrospective review.
- Require signed commits where supported by the account's policy and key management.
- Protect release tags and retain recovery points before material migrations.

**Enforcement status:** NOT VERIFIED / NOT CONFIGURED BY THIS CHANGE. The available GitHub integration returned HTTP 403 for the branch-protection read endpoint and exposes no branch-protection write action. This PR therefore records the required policy but does not claim that GitHub has enforced it. A repository administrator must apply the rules in GitHub Settings → Branches / Rulesets, then record a screenshot/export or API evidence, rule ID, scope and verification date in the audit register.

## 6. Audit and assurance records

Maintain the following minimum records in version control:

- decision log with authority, evidence, conditions and outcome;
- source inventory with owner, canonical status, default branch, tree/commit SHA and content counts;
- migration manifest with source/destination path mapping and blob-SHA comparison;
- access review register and exceptions;
- branch-protection evidence and bypass log;
- workflow run and test evidence;
- risk, finding, corrective-action and retest register;
- conflict-of-interest declarations and independent assurance reports;
- acceptance record with residual risks and rollback evidence.

Records must be append-only in substance: correct errors through a dated amendment, never silently rewrite a prior decision or backdate an approval.

## 7. Independent assurance

The independent reviewer must not author, implement, approve, deploy or directly manage the control being tested. For material governance or migration changes, the reviewer verifies:

1. authority and scope;
2. source and destination identity;
3. preservation of source records and hashes;
4. access and branch controls;
5. automated test evidence and manual review;
6. open risks, rollback and acceptance criteria.

A workflow pass is evidence only of the checks actually executed. It is not proof of constitutional ratification, branch protection, access security, runtime deployment or operational acceptance.

## 8. Review cadence and open actions

- Monthly: decision, risk, corrective-action and migration-register review.
- Quarterly: access, custodian, branch-rule and workflow-control review.
- On every material release: independent change review and provenance verification.
- Immediately after an incident: access review, evidence preservation and corrective-action record.

Open actions at this baseline:
1. Record named custodians and accepted delegations.
2. Apply and independently verify main-branch protection.
3. Export the actual collaborator/access list and complete an access review.
4. Record a conflict-free independent assurance reviewer and first control review.
5. Capture successful workflow run IDs and test coverage for this branch and subsequent main releases.

**Control status:** Defined in documentation; implementation and independent verification are not yet certified complete.
