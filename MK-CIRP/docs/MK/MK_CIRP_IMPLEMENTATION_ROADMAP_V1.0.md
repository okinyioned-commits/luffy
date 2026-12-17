# MK-CIRP Implementation Roadmap V1.0

**Roadmap ID:** MK-CIRP-ROADMAP-001  
**Status:** Controlled implementation roadmap — approval and delivery gates remain open  
**Authority:** MK-CIRP-DEC-001  
**Parent instrument:** MK Constitution V1.0  
**Repository of record:** RAID111 — `obedokinyi168-lgtm/Raid111`

## Stage register

| Stage | Work package | Required evidence / exit gate | Status at 16 Dec 2026 |
|---|---|---|---|
| 0 | Identity, scope and authority | Decision record and controlled entry | Decision recorded |
| 1 | Framework V1.0 | Complete framework review draft | Initial draft prepared |
| 2A | Constitutional/documentary review | Review report against controlling instruments | Completed for retrieved instruments |
| 2B | Framework Revision 1 | Revised draft and change summary | Review draft prepared; approval pending |
| 3 | Eight division mandates | Eight reviewed charters and approved delegations | Draft prepared; approval pending |
| 4 | Audit manual and templates | Procedures, criteria, notice, evidence index, report, response and appeal templates | Review drafts prepared in RAID111; approval pending |
| 5 | Controlled registers | Audit universe, findings, risk, corrective action, approvals, evidence and verification registers | Register designs and data dictionary prepared in RAID111; approval and live setup pending |
| 6 | Repository and technical architecture | RAID111 records layout, access model, data model, security and backup plan | Repository designated; detailed controls pending |
| 7 | Active application | Working audit-management software and source code | Not started |
| 8 | Test and pilot | Test evidence, security review, user acceptance and pilot report | Pending |
| 9 | Baseline audit MATRIX 1–8 | Eight individual audit reports and consolidated analysis | Pending |
| 10 | Rectification cycle | Approved correction decisions, implementation evidence and verification reports | Pending |
| 11 | Operational activation | Formal activation decision, accountable roles, schedule and support | Pending |
| 12 | Continuous assurance | Periodic audit calendar, performance dashboard and annual review | Pending |

## Mandatory audit sequencing

The mandatory audit universe is MK constituent MATRIX 1–8 under MK-CIRP-DEC-001 as prospectively amended by MK-CIRP-DEC-002. Each of the eight systems must receive an individual baseline audit. Risk may determine sequencing and depth but may not permanently exclude a constituent MATRIX. JK (formerly MATRIX 9) is independent and excluded from mandatory MK-CIRP audits unless it separately accepts a voluntary assurance engagement.

## Repository and system boundaries

- RAID111 is the central repository of record for MK-CIRP governance and cross-MATRIX assurance records.
- Store MK-CIRP instruments and central records under `docs/MK/`; link them from the master register and repository index.
- Preserve each MATRIX's originating repository/workspace and authoritative internal records.
- Do not transfer ownership or silently rewrite source instruments.
- BOT PROGRAM is excluded from MK-CIRP migration and operating repository.
- No automated system may silently alter a constitution, charter or approved code.
- AI-assisted findings require human review and traceable evidence.

## Technical implementation principles

- Begin with read-only inspection and evidence indexing.
- Link findings to source records by stable identifiers.
- Separate proposed corrections, approved changes, implemented changes and verified closures.
- Enforce role-based access, least privilege, audit logging, secure backups and data minimisation.
- Do not store credentials or unnecessary sensitive content in source control.
- Test security, permissions, recovery, logging and audit trails before pilot.
- Software availability does not establish institutional approval or operational acceptance.

## Current verified position

The MK Constitution V1.0 and Independent Compliance and Audit Charter V1.0 are ratified and recorded in RAID111. MK-CIRP-DEC-001 records authority to develop the framework and initiate/schedule mandatory MATRIX 1–8 audits. Framework Revision 1 and eight division mandates are review drafts. No MK-CIRP divisions are established, no officers are appointed, no application has been built, no pilot has been completed and no MATRIX 1–8 baseline audit is certified complete by this roadmap.

## Stage 4 deliverables prepared

- `docs/MK/MK_CIRP_AUDIT_MANUAL_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_OPERATIONAL_AUDIT_TEMPLATES_V1.0_REVIEW_DRAFT.md`

Both are review drafts only. They do not authorise operational audits beyond the authority already recorded, grant access, establish divisions or roles, or approve technical testing. Access/data handling, retention, escalation and appeal controls require competent approval before operational use.

## Stage 5 deliverables prepared

- `docs/MK/MK_CIRP_AUDIT_UNIVERSE_REGISTER_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_CONTROLLED_AUDIT_REGISTERS_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_REGISTER_DATA_DICTIONARY_V1.0_REVIEW_DRAFT.md`

These are proposed register designs and field definitions, not a live database or active audit register service. The audit universe is MATRIX 1–8 under MK-CIRP-DEC-002; JK is excluded from mandatory audits. This register does not assert that any baseline audit has started or passed. Access, retention, stewardship, permissions, secure evidence storage and change-control arrangements require approval before live use.

## Next exit gates

1. Competent MK authority review and decision on Framework V1.0 Revision 1 and the establishment instruments.
2. Formal approval/ratification record.
3. Review and approval of eight division mandates and appointments/delegations.
4. Review and approval of the Audit Manual, templates, access protocol and appeal route.
5. Approval of register ownership, data handling, retention, permissions and change control; then live register setup.
6. Technical architecture and application build approval.


## 7. Current institutional and audit-scope direction — 17 December 2026

MK-CIRP remains a permanent MK-wide assurance framework in development. Under MK-GOV-DEC-2026-12-17-002 and MK-CIRP-DEC-002, its mandatory audit universe is MATRIX 1–8 only. JK (formerly MATRIX 9) is an independent external system and is excluded unless it separately accepts a voluntary, written, purpose-limited assurance engagement.

Each MATRIX retains its own identity, mandate, originating records, repository/workspace and version history. This scope direction does not itself establish divisions, appoint officers, grant access, approve expenditure, adopt draft procedures or activate operations.

## 8. Establishment work package

The establishment package is tracked in `docs/MK/MK_CIRP_ESTABLISHMENT_BLUEPRINT_V1.0_REVIEW_DRAFT.md`. It consolidates the institutional design, eight-division operating model, decision-right boundaries, staffing/appointment controls, records and technology requirements, approval instruments, readiness tests and activation conditions.

The programme must maintain the following distinct states: prepared; reviewed; approved/ratified; appointed/delegated; implemented; tested; independently verified; activated. No status may be inferred from a GitHub merge. No later state may be inferred from an earlier one.

## 9. Immediate next actions

1. Complete line-by-line consistency review of the framework, eight division mandates, audit manual, templates and register designs against the MK Constitution and ratified Independent Compliance and Audit Charter.
2. Submit the establishment blueprint and companion instruments to the competent MK authority for formal review and recorded decisions.
3. Obtain separate approval for division establishment, appointment process, delegations, access, confidentiality, retention, appeal and resourcing.
4. Establish approved controlled registers and evidence storage with least-privilege access, logging, backup and recovery tests.
5. Approve technical requirements before building the application; test security, access boundaries, audit trails and recovery before pilot.
6. Complete the MATRIX 1–8 audit cycle and record individual reports, responses, corrective-action decisions and verification evidence.
7. Issue a separate operational activation decision only after all mandatory readiness gates pass.

## 10. Non-negotiable establishment safeguards

- MK Constitution V1.0 and the ratified Independent Compliance and Audit Charter are preserved; any amendment follows their prescribed competent approval route.
- MK-CIRP is institutionally independent in assurance work but remains constitutionally subordinate to the MK Constitution and competent MK authority.
- Audit authority permits routine audit initiation/scheduling under MK-CIRP-DEC-001; it does not confer unrestricted access, intrusive testing, production modification, expenditure or appointment powers.
- Each MATRIX retains its own identity, mandate and authoritative source records. RAID111 remains the central MK-CIRP coordination and assurance repository; it does not absorb MATRIX source repositories.
- BOT PROGRAM remains excluded from MK-CIRP migration and operating repository.
- No finding is closed without evidence-based verification or an explicit competent residual-risk decision.
- No software feature may silently amend an approved instrument or replace human approval.
- Public repository history must not be used as a confidential evidence vault; sensitive material requires an approved secure store.
