# EASTBLUE System and Code Register — Template

**Register ID:** EB-REG-001  
**Version:** 0.1.0-draft  
**Status:** Schema plus populated preliminary companion registers; entries remain subject to system validation and operational testing

## 1. System inventory fields

| Field | Description |
|---|---|
| Canonical system ID | Stable identity assigned by the competent system authority |
| Official name | Current approved name |
| Originating system/authority | Source of mandate and identity |
| Governing instrument | Path/reference, version and status |
| Competent authority | Authority for decisions within the system |
| Delegation | Scope and evidence of any delegated power |
| Repository | Canonical repository and access classification |
| Accountable contact | Verified role/contact, not an assumed appointment |
| Status | Draft / approved / implemented / tested / deployed / verified / accepted / suspended |
| Dependencies | Documented interfaces and dependencies |
| Last verified | Date, reviewer and evidence |
| Audit coverage | Scope, period and limitations |

## 2. Code inventory fields

| Field | Description |
|---|---|
| Canonical code ID | Identifier from the competent registry |
| Historical aliases | Preserved legacy identifiers |
| Name and purpose | Approved description and function |
| Originating system | System that owns the source record |
| Custodian | Verified accountable role |
| Governing authority | Applicable instrument and competent decision-maker |
| Lifecycle state | Proposed / approved / active / deprecated / terminated / historical |
| Repository/path | Canonical source location |
| Dependencies | Systems and components using the code |
| Collision/duplicate review | Result, scope and date |
| Provenance | Source decision, version and audit trail |

## 3. Active status and contribution fields

For every code, maintain lifecycle, runtime, duty-performance and project-contribution status as separate dimensions. Record status evidence, observation window, last verified timestamp, reviewer, confidence and status history. Use `ACTIVE — VERIFIED` only when authorization, deployment (where applicable), current runtime evidence, mandatory duty tests and accountable custody are evidenced. Otherwise use `ACTIVE — UNVERIFIED`, `DEGRADED`, `UNKNOWN`, `SUSPENDED` or another accurate state. See `EASTBLUE/registers/code-activity-and-contribution-dashboard.md`.

For each duty, record the approved requirement, expected input/output, acceptance criteria, test method, latest result and evidence. For each project, record approved assignment, delivered output, receiving project/component, acceptance evidence, contribution period, dependency criticality and impact if unavailable.

For every limitation, record category, evidence, impact, affected duties/projects, proposed solution, approval authority, action owner, due date, success criteria, retest and residual risk. Proposed solutions are not approved changes until the competent authority accepts them.

## 4. Finding register fields

Finding ID; audit ID; affected system/code; criterion; condition; cause; consequence; severity; evidence references; confidence; affected owner; recommendation; response; action ID; due date; retest; closure authority; status.

## 5. Corrective-action register fields

Action ID; originating finding; action description; accountable system; action owner; approval authority if required; due date; dependencies; progress evidence; test criteria; retest result; residual risk; closure decision and date.

## 6. Data quality rules

- Do not invent IDs, owners, approvals, dates or statuses.
- Use UNKNOWN or NOT VERIFIED where evidence is absent.
- Keep historical identifiers as aliases; never silently recycle them.
- Preserve the originating system's canonical record and cite its exact version.
- Distinguish EASTBLUE observations from originating-system declarations.
- Mark stale, incomplete, inaccessible or conflicting evidence explicitly.
- Restrict sensitive data and store references/redacted evidence where possible.

## 7. Initial population status

The initial Raid111 code inventory and preliminary status population are recorded in `raid111-code-inventory-baseline.md` and `code-duty-and-project-status-register.md`. These are documentary desk-review outputs, not runtime certification. No code is marked ACTIVE — VERIFIED. MATRIX 8 is tracked as a current system separately from historical CODE identifiers. JK and OBEJOSEMATRIX are outside the repository audit scope unless they authorize a specific assessment.
