# Common Standard — System Duty Verification

**Document ID:** EB-VP-STD-001  
**Version:** 0.1.0-draft  
**Status:** Proposed method; requires EASTBLUE authority and relevant system approval before use

## 1. Evidence and authority hierarchy

For each system, obtain and record:
1. Current ratified constitution, charter or mandate and all amendments.
2. Competent adoption/ratification decisions and valid delegations.
3. Approved division/office register and authoritative duty catalogue.
4. Current approved operating procedures, technical specifications and acceptance criteria.
5. Versioned implementation, deployment, test, monitoring and project records.
6. Receiving-party acceptance or formal rejection for project outputs.

A README, conversation note, roadmap or file name is a locator or secondary description unless the competent authority designates it as authoritative. Contradictory records must be logged and referred; do not choose a preferred version without authority.

## 2. Required test record

Every authorized test record must contain:
- system and canonical identifier;
- authoritative duty ID and source clause;
- approving authority and exact authorization reference;
- test case ID, objective, risk and scope;
- environment and version/build;
- date/time and test operator;
- test data classification and confirmation that synthetic data is used where possible;
- prerequisites and expected result;
- actual result and retained evidence reference;
- pass/fail/blocked/not-run status and rationale;
- defect/risk ID, severity and impact;
- corrective owner and due date, when accepted by that owner;
- independent reviewer and retest result;
- competent authority's final decision.

EASTBLUE planning labels (for example EB-M3-TD-02) are not substitutes for the system's official duty identifiers.

## 3. Test types and authorization

**Type A — Documentary review:** compare current approved instruments, registers, logs and output records. Access still requires permission.

**Type B — Synthetic desk test:** walk through a process or validate a synthetic example without contacting production services or changing records.

**Type C — Non-production functional test:** execute an approved test against a named sandbox/test environment, with named operator, bounded dataset, rollback and stop conditions.

**Type D — Production observation:** read-only health/telemetry review under explicit written authorization, approved time window, defined monitor and data limits.

**Type E — Production change or intrusive test:** outside the authority of this pack. Requires a separate system-owner change approval, impact/risk review and execution plan; EASTBLUE does not authorize it.

No test is run merely because it appears in this document. No test runs against JK or OBEJOSEMATRIX without their separate, specific authorization.

## 4. General acceptance rules

A duty-level test may be recorded as PASS only when:
- the duty and acceptance criterion are confirmed in an authoritative instrument;
- the approved scope/environment/version matches the test record;
- the expected result is achieved and evidenced;
- source provenance, completeness and reproducibility are adequate for the duty;
- required permission and audit controls work;
- no unresolved critical defect invalidates the result;
- an independent reviewer checks the evidence.

Use FAIL only where an authorized test demonstrates a material unmet criterion. Use BLOCKED where access, prerequisites or authority are absent. Use NOT TESTED where no test has been performed. Use UNKNOWN where status cannot be established from available evidence. Do not convert a blocked or untested condition into failure.

## 5. Project contribution acceptance

A contribution requires a project identifier, project authority, approved assignment, specified output/service, version, delivery date, receiving component, acceptance criteria, receipt and acceptance decision. Assignment, participation, code commits or presence of a file alone do not prove an accepted contribution.

## 6. Defect and retest

Findings must identify condition, evidence, criterion, impact, root cause (when established), severity, affected systems, proposed action and competent action owner. An action is not accepted until its owner/authority acknowledges responsibility. Closure requires evidence plus independent retest and a decision by the competent authority.

## 7. Stop conditions

Stop and preserve the record if authorization is missing or exceeded; source records conflict on authority; unexpected sensitive data is encountered; test activity may affect production; security/privacy boundaries are unclear; a destructive or irreversible effect is possible; or evidence indicates a critical safety, integrity or security issue.

## 8. Status vocabulary

Keep separate:
- lifecycle: proposed / approved / implemented / tested / deployed / accepted / suspended / deprecated / terminated;
- runtime: running-observed / degraded / unavailable / not-running / unknown / not-applicable;
- duty: fulfilling / partially-fulfilling / not-fulfilling / not-tested / blocked / not-applicable;
- project: contribution-accepted / at-risk / blocked / no-recent-accepted-output / not-assigned / unknown.

A documentary review is not a runtime check. A passing sandbox test is not production acceptance.
