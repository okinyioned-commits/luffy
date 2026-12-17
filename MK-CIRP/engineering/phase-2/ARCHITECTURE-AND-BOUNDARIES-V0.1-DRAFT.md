# MK-CIRP Technical Architecture and System Boundaries

**Document ID:** MK-CIRP-ENG-ARCH-001  
**Version:** 0.1.0-draft  
**Status:** Engineering proposal — not approved for production or operational use  
**Work package:** Phase 2 / Roadmap Stage 6 (repository and technical architecture)  
**Authority boundary:** MK Constitution V1.0; ratified MK Independent Compliance and Audit Charter V1.0; MK-CIRP-DEC-001; MK-CIRP-DEC-002  
**Working copy:** `okinyioned-commits/luffy/MK-CIRP`  
**Designated destination:** `okinyioned-commits/luffy/MK-CIRP`  
**Origin and historical provenance:** `obedokinyi168-lgtm/Raid111`  
**Migration scope:** non-constitutional MK-CIRP material only; constitutional instruments are excluded.

## 1. Purpose

Define a secure, auditable and modular architecture for a future MK-CIRP application. This document is a design proposal only. It does not establish divisions, appoint officers, grant access, authorise expenditure, approve a technology vendor, permit production changes, or activate the system.

MK-CIRP's mandatory audit universe remains MATRIX 1–8. JK is an independent external system and is excluded from mandatory audit jurisdiction. Any voluntary JK engagement requires JK's separate written acceptance and a purpose-limited agreement. BOT PROGRAM remains excluded.

## 2. Architectural principles

1. **Authority before automation:** software may implement only approved procedures and permissions.
2. **Read-only by default:** initial integrations inspect authorised evidence; they do not write to source systems.
3. **Source sovereignty:** each MATRIX retains its repository, records, identity and internal authority.
4. **Evidence traceability:** every assessment links to criteria, source references, reviewer, time and method.
5. **State separation:** proposed, approved, implemented, tested, independently verified and closed are distinct states.
6. **Least privilege:** users receive only the minimum approved access needed for assigned duties.
7. **Human accountability:** AI-assisted extraction or analysis is a draft aid; a qualified human reviewer owns the final assessment.
8. **Reversibility:** changes to MK-CIRP records are versioned and recoverable; source-system changes are outside this application's write scope.
9. **Data minimisation:** store evidence metadata and controlled references first; store copied content only where a documented lawful and approved basis exists.
10. **Fail safely:** unavailable, stale, contradictory or incomplete evidence must remain visibly unresolved.

## 3. Proposed logical architecture

### A. User and presentation layer
- Reviewer workspace for assigned audits and evidence review.
- System-owner response workspace for factual responses and corrective-action evidence.
- Governance workspace for decisions, approvals and scope records.
- Read-only assurance dashboard with explicit data freshness and evidence coverage.
- Administrative console for approved account, configuration and retention administration.

### B. Application/API layer
- Identity and session service.
- Audit planning and scope service.
- Criteria and control-library service.
- Evidence index and provenance service.
- Finding and risk assessment service.
- Response, appeal and corrective-action service.
- Verification and closure service.
- Reporting and dashboard service.
- Append-only audit-event service.
- Notification service, disabled until delivery channels and recipients are approved.

### C. Data layer
- Relational records store for structured audit objects.
- Evidence metadata store containing source identifiers, hashes where lawful, timestamps, classification and access restrictions.
- Object storage only for approved evidence copies, with encryption and retention controls.
- Immutable or tamper-evident event history for material actions.
- Backup and recovery copies separated from the primary environment.

### D. Integration layer
- Read-only repository metadata adapters, enabled one source at a time after written scope approval.
- Manual evidence-reference intake as the initial fallback.
- Export interfaces for reports and approved registers.
- No automatic cross-repository writes, credential collection, privilege escalation, production mutation or unrestricted crawling.

## 4. Component responsibilities and non-responsibilities

| Component | Responsibility | Must not |
|---|---|---|
| Identity | Authenticate users and enforce assigned roles | Create institutional appointments |
| Scope | Record audit authority, system, period and exclusions | Expand jurisdiction |
| Criteria | Version audit criteria and map evidence | Invent constitutional requirements |
| Evidence | Track provenance, integrity metadata and access | Treat missing evidence as failure |
| Findings | Record supported observations and risk | Make final constitutional decisions |
| Response | Capture factual response and appeal | Suppress or rewrite original findings |
| Corrective action | Track proposed and approved actions | Implement changes in source systems |
| Verification | Record independent retest evidence | Self-verify conflicted work |
| Reporting | Present traceable status and limitations | Display unsupported green/compliant states |
| Integration | Retrieve approved read-only metadata | Alter source repositories |

## 5. Core workflow

1. Record the authority instrument and approved scope.
2. Create an audit plan, criteria set and evidence request list.
3. Assign an authorised audit lead and reviewers through a separate appointment/delegation record.
4. Collect evidence references through approved read-only or manual routes.
5. Validate provenance, access basis, completeness and freshness.
6. Record criterion-level results with explicit evidence status.
7. Draft findings with source links, limitations and risk rationale.
8. Provide the affected system an opportunity for factual response.
9. Submit proposed corrective action to the competent decision-maker.
10. Record the approval or rejection decision separately from implementation.
11. Receive implementation evidence from the responsible system authority.
12. Assign an independent verifier and record retest results.
13. Close only with verified evidence or an authorised residual-risk decision.
14. Publish reports only to approved recipients and within approved classification.

## 6. Repository and authority boundaries

- Luffy is the designated canonical administrative and development home for non-constitutional MK-CIRP content after item-level migration and verification.
- All MK constitutional instruments are excluded from this migration and remain preserved at their originating source. This repository direction does not amend them or transfer powers reserved by them.
- RAID111 is retained as the historical provenance source; no source history or records are to be deleted or rewritten.
- MATRIX 1–8 remain the mandatory audit universe under MK-CIRP-DEC-002.
- JK is excluded from mandatory audits; voluntary work requires separate written acceptance.
- BOT PROGRAM remains outside this system's operating scope.

## 7. Deployment topology proposal

Use three separated environments if and when approved:

- **Development:** synthetic or redacted test data; no production credentials.
- **Test/staging:** controlled test accounts and seeded test records; production access prohibited.
- **Production:** provisioned only after architecture approval, security review, recovery testing, user acceptance and a separate activation decision.

No environment is currently represented as provisioned or deployed.

## 8. Technology selection gate

No stack is selected by this document. A later options paper should compare:
- supported language/runtime and maintenance capacity;
- relational database and migration support;
- authentication and role-based access;
- encryption and key management;
- audit-event integrity;
- backup and restore;
- hosting jurisdiction, privacy and cost;
- accessibility and usability;
- dependency and vulnerability management;
- exportability and exit strategy.

Selection requires a documented technical recommendation, cost/risk assessment and competent approval before procurement or provisioning.

## 9. Acceptance criteria for this design

- Every component has a defined responsibility and prohibited action.
- All mandatory state transitions are explicit and auditable.
- Read-only integration is the default.
- MATRIX autonomy and MK authority boundaries are represented in the design.
- Evidence access, classification, retention and appeal controls have owners and approval gates.
- No sensitive data or credentials are required in source control.
- A threat model, data model, test plan and recovery plan are reviewed before build approval.

## 10. Open decisions

1. Approved technical owner and reviewer.
2. Hosting and data-residency requirements.
3. Identity provider and authentication policy.
4. Evidence classification and retention schedule.
5. Permitted source adapters and scope-specific access procedures.
6. Technology stack and procurement authority.
7. Production support, incident response and recovery ownership.

**Disposition:** Draft engineering design prepared for competent MK review. No production implementation or operational authority is implied.
