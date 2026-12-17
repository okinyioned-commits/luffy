# EASTBLUE Code Activity and Project Contribution Dashboard

**Document ID:** EB-DASH-001  
**Version:** 0.1.0-draft  
**Status:** Proposed control specification; requires ratification, source-system participation and operational acceptance

## 1. Purpose

Provide a continuously maintainable, evidence-backed view of every in-scope code: whether it is authorized, available, functioning, fulfilling its assigned duties, contributing to projects, and subject to known limitations or corrective actions.

The dashboard is an assurance view, not a replacement for the originating system's canonical registry or runtime monitoring.

## 2. Mandatory code record

Every in-scope code record should contain:

| Dimension | Required information |
|---|---|
| Identity | Canonical code ID, name, version, aliases and source |
| Authority | Originating system, governing instrument, competent authority and approval reference |
| Assignment | Approved purpose, duties, inputs, outputs, boundaries and service expectations |
| Lifecycle | Proposed, approved, implemented, tested, deployed, active, suspended, deprecated, terminated or historical |
| Runtime evidence | Last observed execution/heartbeat, environment, test result, availability window and evidence timestamp |
| Duty performance | Duty-by-duty result, expected versus actual output, test method and reviewer |
| Project contribution | Project ID/name, contribution type, dependency/criticality, delivered output, acceptance evidence and period |
| Dependencies | Upstream/downstream codes, interfaces, versions and failure impact |
| Limitations | Technical, authority, capacity, data, integration, security, documentation and operational constraints |
| Solutions | Corrective action, owner, approval route, priority, due date, dependencies, test and retest evidence |
| Assurance | Audit scope, coverage, confidence, last verification, next review and unresolved findings |
| Accountability | Verified custodian, implementation owner and competent closure authority |

Unknown fields must be marked UNKNOWN / NOT VERIFIED, never inferred.

## 3. Separate status dimensions

Do not collapse lifecycle, runtime, duty performance and project contribution into one status.

### 3.1 Lifecycle status
PROPOSED → APPROVED → IMPLEMENTED → TESTED → DEPLOYED → OPERATIONALLY ACCEPTED. Additional states: SUSPENDED, DEPRECATED, TERMINATED, HISTORICAL. Transitions require evidence and the competent authority's approval where applicable.

### 3.2 Runtime status
- **RUNNING / RECENTLY OBSERVED:** successful, timestamped heartbeat or execution evidence within the approved observation window.
- **DEGRADED:** available but one or more material functions or service expectations fail.
- **UNAVAILABLE:** verified failed health check or unavailable service.
- **NOT RUNNING:** evidence confirms no execution in the stated observation period.
- **UNKNOWN:** no reliable current telemetry or authorized inspection.
- **NOT APPLICABLE:** code is not designed for runtime execution.

### 3.3 Duty-performance status
- **FULFILLING:** all mandatory duties tested in scope and passed.
- **PARTIALLY FULFILLING:** some duties pass and at least one material duty is incomplete or failing.
- **NOT FULFILLING:** a mandatory duty demonstrably fails.
- **NOT TESTED:** no adequate test evidence.
- **NOT APPLICABLE:** approved duty set does not apply.

### 3.4 Project-contribution status
- **CONTRIBUTING:** accepted project output or verified service is evidenced in the reporting period.
- **CONTRIBUTING — AT RISK:** contribution exists but a material dependency, quality or continuity risk remains.
- **NO RECENT CONTRIBUTION:** no accepted output in the stated period; this alone does not mean the code is defective.
- **BLOCKED:** contribution cannot proceed due to a documented blocker.
- **NOT ASSIGNED:** no approved project assignment.
- **UNKNOWN:** project mapping or evidence is incomplete.

### 3.5 Overall assurance indicator
Use GREEN / AMBER / RED / GREY only as a summary:
- GREEN: authorized, required checks current, mandatory duties pass, no unresolved critical/high issue that invalidates the claim.
- AMBER: partial performance, degraded operation, stale evidence, material limitation or overdue moderate/high action.
- RED: unauthorized operation, confirmed critical failure, material duty failure or serious unresolved control breach.
- GREY: insufficient evidence, not yet assessed or not applicable.

The indicator must link to its component statuses and evidence. GREY is not a pass. A code may be runtime-running but not authorized, not fulfilling its duties, or not contributing to a project.

## 4. Active-status qualification

A code may be labelled **ACTIVE — VERIFIED** only when all applicable conditions are evidenced:
1. current authorization and valid mandate;
2. approved identity, purpose and accountable custodian;
3. implemented and deployed in the stated environment, where runtime deployment applies;
4. successful current health check or execution evidence;
5. mandatory duties tested against approved acceptance criteria;
6. dependencies and material limitations disclosed;
7. no unresolved critical issue that makes the active claim misleading;
8. evidence timestamp, reviewer and observation window recorded.

If one or more conditions are missing, display **ACTIVE — UNVERIFIED**, **DEGRADED**, **SUSPENDED**, or **UNKNOWN** as appropriate. Never convert an inactive or historical code into active by dashboard edit alone. Only the competent authority can authorize lifecycle transitions.

## 5. Duty-to-evidence matrix

For each assigned duty record: duty ID; requirement/source; expected input; expected output; acceptance criteria; test procedure; test frequency; latest result; evidence reference; defect/finding; action ID; retest result; reviewer.

A code with no approved duty specification cannot be certified as fulfilling its duties. Record the specification gap and refer it to the originating authority.

## 6. Project contribution matrix

For each project relationship record: project ID; project authority; code ID/version; approved role; contribution description; deliverable or service; receiving component; acceptance criteria; evidence; contribution period; dependency criticality; impact if unavailable; known limitation; action owner.

Count contribution only when a verifiable output, accepted deliverable, or measured service is evidenced. Do not equate code existence, repository commits or assigned responsibility with successful project contribution.

## 7. Limitations and solution register

Classify limitations as:
- functional / duty coverage;
- defects / reliability / performance;
- architecture / integration / dependency;
- authority / mandate / approval;
- access / security / privacy;
- data quality / provenance;
- capacity / staffing / continuity;
- testing / observability / documentation;
- project alignment / contribution.

Each limitation must include evidence, impact, severity, affected duties/projects, root cause (if established), proposed solution, options considered, approval authority, action owner, due date, dependencies, success criteria, retest and residual risk. Mark proposals as proposals until approved.

## 8. Dashboard views

1. Portfolio overview: counts by verified lifecycle, runtime, duty and contribution status.
2. Code detail: one full record with evidence and status history.
3. Project view: all codes contributing to a selected project and their accepted outputs.
4. Duty coverage: required duties, pass/fail/not-tested distribution.
5. Limitations and solutions: open findings, owners, due dates, blockers and retest state.
6. Dependency map: upstream/downstream relationships and single points of failure.
7. Evidence freshness: stale, missing, restricted or conflicting evidence.
8. Change history: every status transition, editor, authority, timestamp and reason.

## 9. Freshness and review

Each status must state its observation window and last verified time. The competent authority approves code-specific health-check frequency. Suggested default review bands: critical code daily or per release; high-criticality code weekly; ordinary code monthly; dormant/historical code at lifecycle review. These are proposals, not universal runtime requirements. A stale check automatically downgrades confidence and must not leave a misleading GREEN indicator.

## 10. Integrity and safeguards

- Preserve source-system authority and canonical records.
- Read-only by default; no automatic code modification or deployment.
- Use least-privilege, scoped access and protect secrets.
- Keep immutable or tamper-evident status history where supported.
- Distinguish self-reported status from independently verified status.
- Record audit scope, sampling and confidence.
- Affected systems may challenge factual errors; preserve the response and resolution.
- No performance score or status may be used as a disciplinary conclusion without due process and competent review.
