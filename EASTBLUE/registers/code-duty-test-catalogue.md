# EASTBLUE — Code Duty Test Catalogue and Evidence Controls

**Document ID:** EB-DUTY-TEST-001  
**Version:** 0.1.0-draft  
**Status:** Common test-design baseline; system-specific duty approval and execution pending

## 1. Purpose

This catalogue defines a common method for turning a code's stated duties into testable obligations. It is not a substitute for each MATRIX's constitution, charter, approved duty list or technical specification. EASTBLUE cannot invent mandatory duties for a system or run tests without permission.

## 2. Required duty record

Every duty must have:
- Duty ID and exact wording from the competent authority's source instrument.
- System/code identity and version.
- Authority and approval reference.
- Trigger/input and expected output.
- Preconditions, dependencies and exclusions.
- Acceptance criteria with measurable thresholds where appropriate.
- Test method, environment and permissions.
- Evidence source, timestamp and retention location.
- Result, defect, limitation and reviewer.
- Last successful test, next owner-approved review date.

## 3. Common test families

| Test family | What it establishes | Example evidence | Not established by this test alone |
|---|---|---|---|
| Identity and authority | The tested component is the intended authorized version | Canonical ID, version, commit, approval record | Runtime health or effectiveness |
| Input validation | Inputs are accepted/rejected according to specification | Valid/invalid test vectors and logs | Quality of downstream research |
| Duty execution | A defined duty produces its expected output | Reproducible run and output comparison | Project acceptance |
| Output quality | Output meets factual, methodological or technical criteria | Peer review, source audit, QA checklist | Institutional approval |
| Integration/interface | Authorized input/output exchange works within scope | Contract tests, permission checks, handover receipt | Blanket access rights |
| Security/access | Authorized roles can act and unauthorized roles are denied | Role matrix, access logs, negative tests | Full security assurance without broader review |
| Reliability/recovery | Failure handling, backup and restoration work | Failure injection in approved test environment, restore log | Production resilience if not production-tested |
| Observability | Status can be measured and evidence timestamped | Health endpoint/heartbeat, logs, monitoring record | Duty effectiveness |
| Project contribution | Deliverable is attributable and accepted | Project ID, deliverable, handover and acceptance decision | Continuous runtime activity |
| Lifecycle/change control | Changes are authorized, versioned and reversible | Change request, review, release and rollback evidence | Constitutional authority unless decision is valid |

## 4. Portfolio-specific baseline

| Historical code | Current system | Initial duty-testing position | Required first action |
|---|---|---|---|
| CODE-001 | MATRIX 6 — Academic Research System | NOT TESTED | Recover primary charter and complete section/division register; have MATRIX 6 approve duty catalogue |
| CODE-002 | MATRIX 5 — Technical Research System | NOT TESTED | Resolve version/section provenance; approve technical duty list, environment and test permissions |
| CODE-003 | Terminated historical system | NOT APPLICABLE | Preserve read-only archive; no reactivation test absent new competent decision |
| CODE-004 | MATRIX 2 — Global University Academic Investigation Program | NOT TESTED | Recover primary charter and division register; define source verification and investigation acceptance tests |
| CODE-005 | MATRIX 7 — Theory Development and Knowledge Innovation | NOT TESTED | Authenticate charter and exact division register; define theory/source/validation duties |
| CODE-006 | MATRIX 1 — Business, Economics, Finance and Digital Economy | NOT TESTED | Resolve allocation discrepancy and authenticate charter before duty mapping |
| CODE-007 | MATRIX 4 — Research Operations Framework | PARTIALLY EVIDENCED AT PILOT DOCUMENT LEVEL; NOT INDEPENDENTLY RETESTED | Obtain pilot scope/logs and authority; test intake, evidence tracking, review, lifecycle and handoff in approved environment |
| CODE-008 | MATRIX 3 — Geographical Research System | NOT TESTED | Confirm constitutional status and approved mandate; define spatial/source/data QA tests |
| MATRIX 8 | Independent Global Knowledge, Research and Institutional Development System | NOT TESTED for operational duties | Map exact constitutional duties/registers and test only after authority and implementation readiness |

## 5. Minimum test record

| Field | Entry |
|---|---|
| Test ID | Unique ID |
| Duty ID | Approved source duty |
| System/code/version | Exact tested identity |
| Authority | Decision/delegation and test authorization |
| Environment | Development/staging/production; exact endpoint/build |
| Test data | Synthetic or approved data; classification |
| Preconditions | Dependencies and setup |
| Expected result | Measurable acceptance criteria |
| Actual result | Observed output and log reference |
| Result | PASS / PARTIAL / FAIL / NOT RUN |
| Defect/limitation | Linked action ID |
| Reviewer | Independent reviewer where required |
| Date/time | Timestamp and timezone |
| Retest | New test ID and result |

## 6. Execution safeguards

1. Do not execute code, access production services, or use credentials unless the competent system authority has explicitly authorized the scope.
2. Do not alter production code, data, settings or access rights during an audit.
3. Prefer synthetic data and isolated test environments.
4. A test pass is limited to the tested version, environment, inputs and time window.
5. A commit, build, static scan or unit test does not prove full operational readiness.
6. Independent retesting is required for critical corrective actions.
7. Report unknown or not-tested status honestly; do not infer a failure or success from missing evidence.

## 7. Current portfolio conclusion

The current repository baseline supports documentary identity and some project/pilot artefacts, but it does not provide an approved, fully populated duty catalogue and current test evidence for each code. All code duties remain NOT TESTED except MATRIX 4's limited pilot-level documentary evidence, which has not been independently retested. CODE-003 remains terminated and not applicable.
