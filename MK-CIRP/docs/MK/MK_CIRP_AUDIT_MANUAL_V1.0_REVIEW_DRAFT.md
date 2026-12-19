# MK-CIRP Audit Manual V1.0 — Review Draft

**Instrument ID:** MK-CIRP-MAN-001  
**Version:** 1.0  
**Status:** Review draft; not approved for operational use  
**Owner:** MK-CIRP (proposed system)  
**Authority basis:** MK Constitution V1.0; MK-CIRP-DEC-001; applicable ratified MK instruments  
**Repository of record:** RAID111 — `obedokinyi168-lgtm/Raid111`

## 1. Purpose and application

This manual proposes a consistent, evidence-led method for planning, conducting, reporting and following up MK-CIRP audits. Its intended audit universe is MK constituent MATRIX 1–8. JK (formerly MATRIX 9) is an independent external system and is excluded unless it separately agrees to a scoped assurance engagement. It applies to documentary, constitutional, governance, framework, operational, research/evidence, records, technical and performance assurance.

This is a review draft. It does not itself establish MK-CIRP, establish its proposed divisions, appoint officers, grant system credentials, approve intrusive testing, or authorise changes to a MATRIX or production environment. Operational use requires approval by the competent MK authority and completion of the applicable access, staffing and procedural gates.

## 2. Governing principles

1. **Constitutional supremacy:** MK Constitution V1.0 remains supreme. No audit instrument may amend it.
2. **Mandate preservation:** each MATRIX retains its identity, specialist mandate, originating records, repository/workspace and version history.
3. **Evidence before conclusion:** every substantive finding must identify evidence, criteria, condition, cause where established, effect/risk and recommendation.
4. **Proportionate access:** routine audit initiation authority does not create unrestricted access. Obtain documented permission for restricted records, personal data, credentials, production systems and technical tests.
5. **No silent alteration:** auditors inspect and recommend; competent authorities approve changes; authorised owners implement them.
6. **Fairness:** audited systems receive a factual-accuracy opportunity and may record disagreement.
7. **Traceability:** preserve notices, evidence references, working papers, decisions, responses, approvals and closure evidence.
8. **Status accuracy:** distinguish proposed, drafted, approved, implemented, tested, deployed and independently verified.
9. **Confidentiality and minimisation:** collect only necessary information; protect sensitive material and avoid placing secrets in Git.
10. **Independence and conflicts:** disclose conflicts; where independence is impaired, reassign or record the limitation and obtain independent review.

## 3. Authority and limits

MK-CIRP may, within the authority actually delegated to it:
- initiate and schedule routine audits of MK constituent MATRIX 1–8;
- define audit scope, criteria, timetable and evidence requests;
- inspect records and systems for which lawful/documented access is granted;
- record evidence-linked findings and risk ratings;
- recommend corrective actions and monitor approved actions;
- verify implementation evidence and report closure status.

MK-CIRP may not, solely by virtue of this manual:
- ratify or amend constitutions, charters, codes or approved frameworks;
- appoint officers or establish divisions;
- approve expenditure or transfer repository ownership;
- demand unrestricted credentials or bypass access controls;
- conduct unapproved intrusive/security testing or alter production data;
- compel a system owner to implement an unapproved recommendation;
- certify an uninspected system as compliant or operational.

Where authority is unclear, pause the affected activity, record the issue and refer it to the competent MK authority.

## 4. Audit types

- Constitutional and governance conformity review.
- Mandate, structure and jurisdiction review.
- Framework and document integrity review.
- Operational/workflow effectiveness review.
- Research methodology, source and evidence assurance.
- Records, provenance and archival control review.
- Technical, digital, privacy and security review (authorised scope only).
- Performance, implementation and corrective-action follow-up.

An engagement may combine types, but each objective and criterion must be explicit.

## 5. Audit lifecycle and required outputs

### 5.1 Register and scope
Assign a unique audit ID; identify the MATRIX, accountable contact, objective, scope, exclusions, period, criteria, risks, proposed methods and access needs. Record dependencies and conflicts of jurisdiction.

### 5.2 Notice and planning
Issue an audit notice containing the purpose, authority basis, scope, criteria, timetable, evidence request, interview/inspection plan, confidentiality arrangements, access requirements, response window and escalation contact. Provide reasonable notice unless a documented urgent-risk basis justifies a shorter period.

### 5.3 Evidence collection
Maintain an evidence index. Record source title/ID, originating system, owner, version/date, location, collection date, collector, access classification, relevance, integrity notes and finding links. Preserve originals; use read-only copies where practicable. Do not store passwords, API keys or unnecessary personal data in RAID111.

### 5.4 Interrogation and testing
Use document review, structured interviews, workflow walkthroughs, sample testing, reconciliation and authorised technical tests. State sample selection and limitations. Do not infer system-wide performance from an unrepresentative sample. Stop a test if it risks service disruption, data loss, privacy breach or unauthorised access.

### 5.5 Analysis and findings
For each finding document:
- criterion: the requirement or approved standard;
- condition: what the evidence shows;
- evidence references: exact source IDs/locations;
- cause: only where supported; otherwise mark undetermined;
- effect and risk: actual or plausible consequence;
- severity and rationale;
- recommendation and responsible approval/owner route.

Absence of evidence is recorded as **not evidenced** or **unable to verify**, not automatically as proven non-compliance.

### 5.6 Factual-accuracy response
Share a draft finding schedule with the audited system. Allow a reasonable response period stated in the notice (normally 10 working days unless justified otherwise). Log each response, evidence supplied and auditor disposition: accepted, partly accepted, not accepted, or further verification required. Preserve unresolved disagreement in the final report.

### 5.7 Reporting
Issue a report with executive summary, authority, scope, criteria, methods, limitations, findings, risk ratings, audited-system response, recommendations, good practices and action schedule. Clearly distinguish verified facts, management assertions, auditor analysis and unresolved matters.

### 5.8 Corrective action and approval
A recommendation is not an approved change. Each action must identify the proposed remedy, owner, due date, resources/dependencies, approval authority and evidence required. Constitutional or framework amendments must follow the competent approval route before implementation.

### 5.9 Verification and closure
Verify the delivered change against the approved action and acceptance evidence. Record status as open, in progress, implemented—not verified, verified closed, partially implemented, rejected by competent authority, or accepted residual risk. Closure requires evidence and reviewer identity/date. A rejected action remains visible with its decision and rationale.

### 5.10 Follow-up
Feed unresolved and recurring issues into the next audit cycle. Track overdue actions and material risk escalation. Do not mark an audit complete merely because a report was issued.

## 6. Finding taxonomy

Use one or more of: constitutional conflict; governance/authority defect; mandate ambiguity; structural defect; operational gap; research/evidence weakness; records/provenance weakness; technical/security weakness; implementation/performance gap; duplication/dependency/jurisdiction conflict; good practice.

## 7. Severity and escalation

- **Critical:** credible immediate threat to constitutional integrity, sensitive data, safety, legal compliance or essential system integrity.
- **High:** material governance, security, research-integrity or operational failure.
- **Moderate:** significant weakness with manageable exposure.
- **Low:** limited defect or documentation improvement.
- **Observation:** improvement opportunity without established material failure.

Justify severity using impact, likelihood, scope, existing controls and evidence confidence. Escalate credible critical risks promptly to the competent MK authority and affected system owner; preserve the evidence and avoid unilateral operational intervention unless separately authorised and necessary under applicable law/policy.

## 8. External-system boundary — JK (formerly MATRIX 9)

JK is an independent external system with its own owner-ratified Version 2.0 Constitution and canonical repository. It is not an MK constituent and is outside MK-CIRP's mandatory audit universe. MK-CIRP may review JK only under a separate voluntary, written, purpose-limited engagement accepted by JK. No automatic access, inspection, command or reporting power applies.

## 9. Records, retention and repository control

Store central MK-CIRP instruments and cross-MATRIX assurance records under `docs/MK/` in RAID111, with stable IDs and links from the master register. Preserve originating MATRIX source material in its authoritative repository unless an authorised, documented copy/handover is agreed. Record source URL/path, version, retrieval date and hash where practicable. Apply least privilege, access review, secure backup and retention rules once approved. Public Git history is not a substitute for a controlled confidential evidence store.

## 10. Quality review

Before issue, a reviewer not responsible for the tested work should check scope, criteria, evidence traceability, balanced treatment of responses, severity rationale, confidentiality, recommendations and status wording. Where independent review is unavailable, disclose the limitation.

## 11. Appeals and disputes

An audited system may challenge factual accuracy, scope, process or interpretation in writing, identifying the disputed item and supporting evidence. The audit lead first attempts resolution and records the outcome. Unresolved procedural or authority disputes go to the competent MK authority or an independent reviewer designated by it. An appeal does not erase the original finding or suspend urgent risk notification; both the finding and appeal outcome remain linked.

## 12. Review and change control

This manual remains a draft until approved. On approval, assign an effective date, approving authority and controlled version. Amendments require a change log, review and approval under MK governance. No draft revision supersedes a ratified instrument.

## 13. Approval gate

Before operational use, the competent MK authority must approve: (a) this manual; (b) audit notice and response periods; (c) access and data-handling protocol; (d) escalation and appeal route; (e) retention and confidentiality controls; and (f) accountable roles and delegations.
