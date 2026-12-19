# MK MATRIX 1–8 — Governance, Appointment and Delegation Control Register

**Record:** MK-GOV-EST-2026-12-19-001  
**Version:** 0.1.0-draft  
**Status:** Proposed control register; not an appointment instrument  
**Scope:** MATRIX 1–8

## 1. Control principle

This register establishes the evidence needed to complete governance setup without inventing office-holders or granting authority. Role titles below are functional placeholders only. A role is not staffed until the competent authority issues an appointment decision and the appointee accepts it. A delegation is not effective until its source authority, scope, limits, duration and revocation conditions are recorded.

## 2. Minimum role architecture per independent MATRIX

| Role ID | Functional role | Core responsibility | Minimum evidence before active |
|---|---|---|---|
| GOV-01 | Competent approving authority | Constitution, charter, reserved decisions and appointments | Authority clause and valid decision reference |
| GOV-02 | Accountable system lead | Strategy, resources, risk and operational accountability | Appointment and accepted terms of reference |
| GOV-03 | Research/technical operations lead | Day-to-day workflow and delivery | Appointment, competency evidence and role scope |
| GOV-04 | Records and provenance custodian | Source register, version history, preservation and custody | Appointment, records mandate and access approval |
| GOV-05 | Quality and integrity reviewer | Independent quality, reproducibility and release review | Appointment and independence/conflict declaration |
| GOV-06 | Security/privacy/data steward | Access, data classification, retention and incident escalation | Appointment, approved policy and access authorization |
| GOV-07 | Technical administrator | Environment, configuration, backups and deployment controls | Appointment, least-privilege access and change authorization |
| GOV-08 | External liaison / handover officer | Purpose-limited coordination with other systems | Appointment and written recipient/interface authority where needed |

A person may hold multiple compatible roles only where the governing instrument permits it and the conflict/segregation rationale is recorded. A person must not independently approve their own high-impact work where independent review is required.

## 3. MATRIX-specific appointment and delegation status

| MATRIX | Governance source baseline | Appointment status | Delegation status | Next required evidence |
|---|---|---|---|---|
| 1 | CODE 6 identity/allocation conflict unresolved | NOT AUTHENTICATED | NOT AUTHENTICATED | Founding charter and competent allocation decision before appointments |
| 2 | CONTENT V2 and CODE 4 identity conflict unresolved | NOT AUTHENTICATED | NOT AUTHENTICATED | Founding CONTENT V2 instrument, formal allocation and 15-division schedule |
| 3 | Constitution remains draft; divisions approved in principle | NOT AUTHENTICATED | NOT AUTHENTICATED | Formal ratification, then role appointments |
| 4 | CODE 7 founding dossier and ORION mobilisation registers recovered; adoption status still requires decision evidence | NOT AUTHENTICATED | NOT AUTHENTICATED | Competent adoption decision, final role schedule and accepted appointments |
| 5 | CODE 2 archive/version pack recovered; institutional charter and exact division schedule outstanding | NOT AUTHENTICATED | NOT AUTHENTICATED | Competent charter/adoption and division schedule |
| 6 | CODE 001 V1–V6 and implementation-control workbook recovered; formal acceptance pending | NOT AUTHENTICATED | NOT AUTHENTICATED | Competent charter/approval and appointment decisions |
| 7 | CODE 5 identity recorded; primary charter and exact division schedule outstanding; CODE 4 allocation conflict remains | NOT AUTHENTICATED | NOT AUTHENTICATED | CODE 5 primary charter, allocation resolution for CODE 4, authenticated schedules |
| 8 | Constitution V1.0 ratification recorded, complete original pack not yet authenticated | NOT AUTHENTICATED | NOT AUTHENTICATED | Authenticate ratified schedules and authority clauses, then appointment decisions |

## 4. Appointment record schema

Every appointment decision must contain:
- appointment ID and system ID;
- exact office/role title and mandate reference;
- appointing authority and constitutional/charter clause;
- appointee identity and acceptance;
- start date, term/end date and renewal conditions;
- powers, reserved matters and reporting line;
- conflicts of interest and segregation-of-duties assessment;
- access permissions requested separately from the appointment;
- decision record, signature/attestation and publication/access classification.

## 5. Delegation record schema

Every delegation must contain:
- delegation ID, delegator and source authority;
- delegate and role;
- exact powers and actions delegated;
- excluded/reserved powers;
- scope, system, data and geographic limits;
- financial/technical thresholds where applicable;
- start, expiry, review and revocation conditions;
- sub-delegation rule;
- accountability and reporting requirements;
- record of acceptance and effective date.

Delegation cannot exceed the delegator's own authority. Appointment does not automatically grant repository administrator, production, database, personal-data or cross-MATRIX access.

## 6. Registers to establish after competent approval

1. Office and appointment register.
2. Delegation and reserved-authority register.
3. Responsibility and decision-rights matrix.
4. Conflict-of-interest and independence register.
5. Access authorization register.
6. Training and competence register.
7. Governance decision and meeting register.
8. Review, expiry and revocation register.

## 7. Implementation status

This document is a controlled design artifact. It does not appoint the user or any other person, create governance offices, grant access, amend a constitution or authorize a deployment. All eight systems currently remain at **governance design / evidence recovery** for any role whose appointment instrument is not present and authenticated.
