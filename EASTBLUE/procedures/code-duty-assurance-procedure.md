# EASTBLUE Code Duty Assurance and Remediation Procedure

**Procedure ID:** EB-PROC-002  
**Version:** 0.1.0-draft  
**Status:** Proposed; requires ratification, authorized access and operational acceptance

## 1. Objective

Establish a repeatable process to verify that each authorized code performs its assigned duties, remains in its declared lifecycle/runtime state, and makes an evidenced contribution to assigned projects. Identify limitations, agree solutions with the competent authority, and verify corrective action.

## 2. Entry controls

Before inspection or testing, confirm audit mandate, target code, scope, criteria, access authorization, environment, data classification, safety constraints, test window, system contact and conflict declarations. Production tests require explicit authorization and an approved change/test window. Use non-production environments where feasible.

## 3. Procedure

### Step 1 — Discover and identify
Locate the canonical code record and repository/path. Verify ID, aliases, source, version, originating system, custodian and governing instrument. Flag duplicates, collisions, missing provenance and unapproved code.

### Step 2 — Establish authority and duty baseline
Obtain approved purpose, mandate, duties, boundaries, expected inputs/outputs, service expectations and project assignments. If no authoritative duty specification exists, record NOT SPECIFIED and request clarification; do not invent duties.

### Step 3 — Verify lifecycle and deployment
Check approval, implementation, test, release, deployment and acceptance evidence. Distinguish repository presence from deployment and operational use. Confirm the environment and version being assessed.

### Step 4 — Verify runtime activity
Use authorized health checks, logs, monitoring or controlled execution. Record timestamp, observation window, environment, method, result and limitations. If telemetry is absent or access is not authorized, report UNKNOWN rather than assuming inactive or active.

### Step 5 — Test each duty
Map every mandatory duty to acceptance criteria and a reproducible test. Record PASS, PARTIAL, FAIL, NOT TESTED or NOT APPLICABLE, with evidence. Include expected versus actual output, reliability, error handling, security and boundary behavior as relevant. Do not alter production code during assessment.

### Step 6 — Verify project contribution
Map code to approved projects and roles. Inspect deliverables, integration tests, acceptance records, service measures or other evidence of actual contribution. Record contribution period and downstream impact. A commit, assignment or declared role alone is insufficient proof of accepted contribution.

### Step 7 — Identify limitations
Assess functional gaps, defects, dependencies, performance, architecture, data, access, security, authority, capacity, documentation and project alignment. Separate observed facts from suspected causes and recommendations.

### Step 8 — Agree corrective plan
Issue a finding and proposed action with severity, evidence, affected duties/projects, accountable owner, competent approval authority, priority, due date, dependencies, measurable success criteria and rollback/continuity plan where relevant. The originating authority decides whether to approve and implement changes.

### Step 9 — Track and retest
Track implementation evidence. An independent reviewer retests the original acceptance criteria and relevant regressions. Record PASS, PARTIAL, FAIL or UNABLE TO VERIFY. Action completion does not itself close a finding.

### Step 10 — Update status and report
Update the dashboard only with traceable evidence. Record old/new value, timestamp, editor, authorizing decision, test evidence, reviewer and reason. Publish portfolio and project views with coverage, confidence, stale data and exclusions.

## 4. Escalation

Critical or potentially unsafe failure: promptly notify the authorized incident/security contact and competent system authority. Preserve evidence and follow approved incident procedures. EASTBLUE does not independently disable, seize, rewrite or deploy the code.

High findings: prioritized remediation and scheduled follow-up. Moderate/low findings: agreed action or documented risk decision. Only the competent authority may accept residual risk or approve reserved changes.

## 5. Status publication rules

Publish lifecycle, runtime, duty-performance and project-contribution states separately. Display ACTIVE — VERIFIED only when the qualification criteria in EB-DASH-001 are met. Otherwise show ACTIVE — UNVERIFIED, DEGRADED, UNKNOWN, SUSPENDED or the appropriate state. Include last checked time, evidence confidence and reason for any downgrade.

## 6. Independence and fairness

The implementer must not be the sole verifier of closure. Disclose conflicts, allow the affected system to respond, preserve disagreements and correct demonstrable factual errors. Do not infer poor performance from missing access; mark it unable to verify and escalate the access limitation.

## 7. Required outputs

- verified code profile;
- lifecycle and runtime status;
- duty-to-evidence matrix;
- project contribution matrix;
- limitations and corrective-action register;
- test/retest report;
- updated dashboard and status history;
- escalation or risk-acceptance record where applicable.
