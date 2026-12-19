# MK-CIRP Data Model and Controlled Register Schema

**Document ID:** MK-CIRP-ENG-DATA-001  
**Version:** 0.1.0-draft  
**Status:** Proposed logical schema — not approved for live records  
**Work package:** Phase 2 / Roadmap Stage 6  
**Designated destination:** `okinyioned-commits/luffy/MK-CIRP`  
**Origin and historical provenance:** `obedokinyi168-lgtm/Raid111`  
**Migration scope:** non-constitutional MK-CIRP material only; constitutional instruments are excluded.

## 1. Purpose and controls

This document defines a first logical data model for a future MK-CIRP application. It is not a live database, an approved retention schedule, or permission to ingest source-system content. Existing controlled-register drafts remain the documentary baseline until the competent MK authority approves a live implementation.

Use stable identifiers. Preserve original source references. Never overwrite an earlier decision, finding or evidence record to make a later state appear historically true.

## 2. Core entities

| Entity | Primary key | Required relationships | Purpose |
|---|---|---|---|
| System | system_id | source repository, authority records | MATRIX identity and canonical references |
| AuthorityInstrument | instrument_id | issuing authority, version, effective date | Constitution, charter, decision, delegation |
| AuditEngagement | audit_id | system, scope, authority, plan | One bounded audit engagement |
| AuditScope | scope_id | audit, included systems, exclusions | Approved subject, period and boundaries |
| Criterion | criterion_id | framework version, control domain | Versioned audit requirement |
| AuditTest | test_id | audit, criterion, method, reviewer | Planned and performed test |
| EvidenceItem | evidence_id | test/finding, source, custodian | Evidence metadata and provenance |
| Finding | finding_id | audit, criterion, evidence references | Supported observation and risk |
| SystemResponse | response_id | finding, respondent, submitted time | Factual response, correction or disagreement |
| CorrectiveAction | action_id | finding, owner, approval decision | Proposed/approved remedy tracking |
| Verification | verification_id | action, verifier, test evidence | Independent retest and closure recommendation |
| Decision | decision_id | decision-maker, authority instrument, subject | Approval, rejection, deferral or exception |
| UserAccount | user_id | approved role assignment | Authenticated application identity |
| RoleAssignment | assignment_id | user, role, scope, approver | Time-bounded access grant |
| AuditEvent | event_id | actor, action, object, timestamp | Append-only activity history |
| RiskRecord | risk_id | audit/finding, owner, review date | Risk assessment and treatment |
| Report | report_id | audit, version, approver, recipients | Controlled report release |

## 3. Identifier conventions

Suggested prefixes:
- SYS — system identity
- AUTH — authority instrument
- AUD — audit engagement
- SCP — scope record
- CRT — criterion
- TST — audit test
- EVD — evidence item
- FND — finding
- RSP — system response
- ACT — corrective action
- VER — verification
- DEC — decision
- RSK — risk
- RPT — report
- EVT — audit event

Identifiers must be unique, immutable and not reused after cancellation. Human-readable aliases are labels, not primary keys.

## 4. Minimum field specifications

### System
- system_id (immutable)
- canonical_name
- canonical_identifier
- system_type
- canonical_repository_url
- source_of_record (boolean plus explanatory authority reference)
- originating_authority_instrument_id
- custodian_reference (nullable until appointed)
- status (verified / provisional / disputed / retired)
- last_verified_at
- verification_evidence_ids

### AuthorityInstrument
- instrument_id
- title
- instrument_type
- issuing_authority
- version
- status (draft / submitted / approved / ratified / superseded / revoked)
- approval_decision_id
- effective_at
- supersedes_instrument_id (nullable)
- source_location
- content_hash (only where appropriate and lawfully computed)
- verified_by
- verified_at

### AuditEngagement and AuditScope
- audit_id; scope_id
- authority_instrument_ids
- target_system_ids
- purpose
- period_start / period_end
- included_domains
- explicit_exclusions
- permitted_methods
- access_constraints
- approved_by / approved_at
- status (proposed / authorised / scheduled / in_progress / suspended / completed / cancelled)

### Criterion and AuditTest
- criterion_id, framework_version, domain, statement, source_instrument_id, effective dates
- test_id, audit_id, criterion_id, test objective, procedure, sample method, planned reviewer, execution status, result, limitations
- test results: pass / partial / fail / not_applicable / unable_to_test / not_evidenced
- not_applicable requires a recorded rationale and reviewer.

### EvidenceItem
- evidence_id
- source_system_id
- source_repository_or_record
- source_path_or_stable_url
- source_version_or_commit
- source_owner_or_custodian_reference
- collected_by
- collected_at
- collection_method
- access_authority_reference
- evidence_type
- classification
- integrity_hash (nullable; only for an authorised copy or accessible item)
- file_location (nullable; restricted and separately permissioned)
- retention_rule_id
- freshness_status
- limitations
- chain_of_custody_events

Do not put passwords, tokens, private keys, unnecessary personal data or unrestricted copies of protected material in evidence metadata.

### Finding
- finding_id
- audit_id
- criterion_id
- title and factual description
- expected_condition
- observed_condition
- evidence_ids
- limitation_statement
- risk_level and rationale
- status (draft / quality_review / issued / response_pending / action_pending / verification_pending / closed / accepted_risk / withdrawn)
- prepared_by, reviewed_by, issued_at
- system_response_due_at

### Response, action and verification
- response_id: finding_id, respondent authority, response text/reference, submitted_at, disposition
- action_id: finding_id, proposed_action, accountable system owner, target date, approval decision, implementation evidence, status
- verification_id: action_id, verifier, independence/conflict declaration, method, test evidence, result, date, closure recommendation
- verification result: verified_effective / partially_effective / not_effective / unable_to_verify
- closure requires a verification record or a separate authorised residual-risk decision.

### Decision and role assignment
- decision_id, decision_type, authority_instrument_id, competent_decision_maker, exact_scope, decision_text, effective_at, conditions, record_location
- assignment_id, user_id, role, permitted_scope, start/end date, approver_decision_id, conflict declaration, status
- no role assignment is valid merely because a user account exists.

### AuditEvent
- event_id, timestamp_utc, actor_id, action, object_type, object_id, prior_state, new_state, reason, request/session reference, event_integrity metadata
- events are append-only; corrections create a new event referencing the earlier event.

## 5. State-transition rules

1. Draft finding cannot be issued until evidence references and reviewer checks are complete.
2. Issued finding remains preserved when a response is received.
3. A response does not erase or automatically change the finding.
4. Corrective action remains proposed until the competent authority approves it.
5. Implementation evidence does not equal verified closure.
6. The verifier must be independent of the implementation where practicable and disclose conflicts.
7. A risk acceptance requires an authorised decision, scope, rationale, expiry/review date and owner.
8. Reopened findings retain their original history and gain a new verification cycle.
9. Reports are versioned; corrections produce a new report version and correction note.
10. Audit scope changes require a new approval event before the expanded work is performed.

## 6. Data quality and provenance rules

- Record source and collection time for every material evidence item.
- Preserve source version/commit where available.
- Distinguish source fact, reviewer observation, inference and recommendation.
- Record missing, contradictory, inaccessible, stale and unverified evidence distinctly.
- Use controlled vocabularies; avoid free-text variants for state fields.
- Require referential integrity for audit, criterion, evidence and decision links.
- Keep timestamps in UTC and display local time only as a presentation conversion.
- Do not infer approval from a Git commit, merged pull request or repository location.

## 7. Proposed register views

1. System and authority register.
2. Audit universe and engagement register.
3. Criteria and test register.
4. Evidence and provenance index.
5. Findings and risk register.
6. Factual response and appeal register.
7. Corrective-action register.
8. Verification and closure register.
9. Decision and approval register.
10. User role and access assignment register.
11. Audit-event history.
12. Controlled report register.

These are views over linked records, not separate uncontrolled spreadsheets.

## 8. Migration approach

- Inventory current documents and register drafts before schema migration.
- Map existing fields to this logical model without deleting original source fields.
- Preserve original IDs; assign new IDs only where no stable identifier exists.
- Import into a non-production staging dataset.
- Run duplicate, referential-integrity, state-validity and provenance checks.
- Reconcile all exceptions with a human reviewer.
- Obtain data-owner acceptance before any live migration.
- Retain a recoverable snapshot and migration log.

## 9. Acceptance tests for schema design

- Unique and immutable identifiers.
- Valid foreign-key relationships.
- Enforced enumerated states.
- Full audit history for material changes.
- Scope and authority references required before an engagement becomes authorised.
- No closure without verification or approved residual-risk record.
- No role assignment without an approval reference and time boundary.
- Restricted evidence location inaccessible to unauthorised roles.
- Exported report can be traced back to source records and versions.

**Disposition:** Logical schema prepared for technical and competent-authority review. It is not a live register service.
