# MK-CIRP Register Data Dictionary V1.0 — Review Draft

**Schema ID:** MK-CIRP-DATA-001  
**Version:** 1.0  
**Status:** Proposed data dictionary; not an implemented database schema  
**Parent:** MK-CIRP Controlled Audit Registers V1.0 Review Pack

## Entity relationships

- One audit universe entry may have zero or more audit engagements over time.
- One audit engagement may reference multiple evidence items and produce multiple findings.
- One finding may have zero or more corrective actions.
- One corrective action may require one or more approvals/changes and one or more verification events.
- Decisions, exceptions and appeals are linked by stable identifiers; they do not overwrite source records.

## Core entities and required fields

| Entity | Primary key | Required fields | Linked entities |
|---|---|---|---|
| Audit universe | universe_id | canonical_system, official_identity, universe_status | audit |
| Audit | audit_id | universe_id, objective, scope, criteria, status, registration_date | evidence, finding, decision |
| Evidence | evidence_id | audit_id, source_system, title, source_location, provenance, collected_date, classification | finding |
| Finding | finding_id | audit_id, category, criterion, condition, evidence_ids, severity, disposition | action, verification |
| Corrective action | action_id | finding_id, recommendation, approval_status, implementation_status | change, verification |
| Change decision | change_id | related_record, change_class, required_authority, decision_status | action, verification |
| Verification | verification_id | action_id, acceptance_criteria, evidence_examined, result, verifier, verification_date | finding |
| Audit decision / exception | record_id | audit_id, decision_type, authority, date, rationale | any audit record |

## Data type conventions

- IDs: immutable strings using the prefixes defined in the register pack.
- Dates: ISO 8601 calendar date; timestamps include UTC offset where relevant.
- Enumerations: use only the controlled values listed in the register pack unless an approved schema revision adds a value.
- Evidence references: arrays of evidence IDs; do not embed restricted evidence contents in the register.
- Source locations: repository-relative path or stable URI; avoid credentials and signed secret URLs.
- Classification: Public, Internal, Confidential or Restricted, subject to approved MK policy.
- Null/unknown: use an explicit blank or “Not supplied / Not verified” according to field meaning; never fill unknown values by inference.
- Audit trail: retain actor, timestamp, previous value, new value and reason for every material change in the eventual implementation.

## Data quality constraints

1. Every non-universe record links to an existing parent record.
2. An audit ID maps to exactly one universe entry.
3. Evidence IDs and finding IDs are unique and immutable.
4. A final finding must have at least one evidence reference or explicitly document why no evidence could be obtained.
5. A corrective action cannot be marked Approved without a competent decision reference.
6. An action cannot be marked Verified closed without verification evidence, acceptance criteria and verifier identity.
7. A rejected, withdrawn or superseded record remains traceable; do not delete it to hide history.
8. No register status alone proves constitutional compliance or operational readiness.
9. Restricted source material remains in an approved secure store; RAID111 holds only permitted metadata and references.
10. This dictionary is a design artefact, not a deployed database, API or automated workflow.
