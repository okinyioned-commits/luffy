# EASTBLUE Audit and Control Procedure

**Procedure ID:** EB-PROC-001  
**Version:** 0.1.0-draft  
**Status:** Proposed; requires ratification and access authorization

## 1. Purpose

Define a repeatable, risk-based method for auditing systems and codes while preserving system autonomy and audit independence.

## 2. Entry conditions

Before an audit begins, record:
1. audit mandate and requesting/authorizing authority;
2. target system, code or repository and precise scope;
3. applicable criteria and governing instrument versions;
4. authorized access and data-handling limits;
5. auditor, reviewer and conflict declarations;
6. timeframe, sampling method and known limitations.

If authority or access is unclear, do not access the target; seek clarification from the competent authority.

## 3. Audit stages

### Stage 1 — Intake and scoping
Register the request, verify authority, define objectives, exclusions, criteria, stakeholders and deliverables.

### Stage 2 — Baseline capture
Record system/code identity, repository references, versions, status claims, architecture and evidence snapshot. Preserve provenance.

### Stage 3 — Governance and authority review
Check whether mandates, decision-makers, delegations, approval paths, independence and system boundaries are documented and consistent.

### Stage 4 — Code and configuration review
Review identifier uniqueness, provenance, source control, review/approval records, dependency mapping, change history, testing, release controls, rollback and deprecation records. Do not make unapproved changes during an audit.

### Stage 5 — Architecture and operational review
Assess interfaces, data flows, single points of failure, monitoring, backups, recovery, documentation, access control, privacy and operational acceptance evidence.

### Stage 6 — Findings and validation
Each finding must state criterion, condition, evidence, cause where known, impact, severity, confidence and recommendation. Validate factual accuracy with the affected system; record disagreements without suppressing evidence.

### Stage 7 — Reporting and response
Issue a report with scope, method, coverage, limitations, positive controls, findings and recommendations. The competent system authority determines its response and any binding action.

### Stage 8 — Remediation monitoring
Track action owner, due date, milestones, dependencies, evidence and residual risk. EASTBLUE monitors; the originating system implements unless a documented arrangement says otherwise.

### Stage 9 — Independent retest and closure
A reviewer independent of implementation tests the agreed closure criteria. Record pass, partial pass, fail or unable to verify. Only the authority competent under the applicable instrument may accept residual risk or make reserved decisions.

## 4. Code duty and contribution assurance

For code-specific assurance, apply `EASTBLUE/procedures/code-duty-assurance-procedure.md` and publish the distinct lifecycle, runtime, duty-performance and project-contribution states defined in `EASTBLUE/registers/code-activity-and-contribution-dashboard.md`. A running process is not proof that its duties pass; an assigned project role is not proof of accepted contribution. Record limitations and proposed solutions with evidence and approval route.

## 5. Severity model

- **Critical:** credible immediate threat to integrity, confidentiality, availability, safety or lawful operation; urgent escalation.
- **High:** major control failure or material exposure requiring prioritized remediation.
- **Moderate:** significant weakness with bounded impact.
- **Low:** limited weakness or documentation/control improvement.
- **Observation:** improvement opportunity or emerging risk.

Severity must be justified by evidence and impact; it is not a disciplinary label.

## 6. Finding status

Open → response received → action agreed / disputed / risk referred → remediation in progress → ready for retest → verified closed / partially verified / not resolved. A finding cannot be closed solely because an action is marked complete.

## 7. Audit quality safeguards

- Separate audit from implementation and operational ownership.
- Use reproducible tests and record sampling limits.
- Protect restricted data and minimize copies.
- Preserve evidence references, dates and versions.
- Record uncertainty and conflicting source records.
- Escalate suspected compromise through the authorized security route.
- Never claim a system is fully compliant from a limited-scope audit.

## 8. Emergency issues

For a suspected active compromise or imminent material failure, preserve available evidence, avoid destructive actions, notify the authorized security/incident contact and competent system authority, and follow the approved incident procedure. EASTBLUE does not independently seize systems or disable services.

## 9. Reporting cadence

Proposed: risk-based audit schedule; periodic portfolio summary; immediate escalation for critical findings; and a tracked action review. Exact frequency and recipients require approval and capacity assessment.
