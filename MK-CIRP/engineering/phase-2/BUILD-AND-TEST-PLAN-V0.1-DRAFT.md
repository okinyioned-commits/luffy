# MK-CIRP Application Build and Test Plan
**ID:** MK-CIRP-ENG-BUILD-001 | **Version:** 0.1.0-draft | **Status:** Proposed plan; no build or deployment authorization implied.

## Delivery sequence
**A — Design review:** reconcile architecture, schema and threat model with MK constitutional instruments and decisions; confirm MATRIX 1–8 scope and exclusions; identify data owners, technical owner and independent reviewer. Exit: documented competent review decision.

**B — Development foundation:** after approval, select runtime/database/hosting; create isolated environment with synthetic data; establish repository structure, code review, dependency policy, automated formatting/linting/tests and secret management. Exit: reproducible build and baseline pipeline.

**C — Minimum viable application:** implement in order: identity/session and role assignments; system/authority register; audit engagement/scope; criteria/tests; evidence metadata/provenance; findings/risks; respondent/appeal workflow; action approvals/tracking; independent verification/closure; controlled reports and audit events. Exit: end-to-end workflow in isolated test environment.

**D — Controlled integration:** begin with manual references. Add one read-only source metadata connector only after source-specific written scope and permissions. Record source identity/path/version/time/method. Fail closed when permissions are insufficient. Exit: source-owner acceptance and permission/traceability tests.

**E — Security/resilience:** authentication, authorization, cross-scope isolation, dependency/code scans, event integrity, backup/restore and independent security review. Critical/high defects block pilot. Exit: documented security acceptance.

**F — Pilot:** select a bounded approved scope within MATRIX 1–8; define criteria, users, data classification, access and stop conditions; complete a human-reviewed lifecycle; document response, action, verification, defects and lessons. Exit: pilot report and separate acceptance decision.

## Proposed repository layout
```
MK-CIRP/
  engineering/phase-2/
  application/{api,domain,services,persistence,integrations,reporting}/
  tests/{unit,integration,security,acceptance}/
  operations/{deployment,backup-recovery,incident-response}/
  decisions/
```
This is a proposal; create application directories only after build approval.

## Test strategy
| Layer | Evidence |
|---|---|
| Unit | Domain/state validation results |
| Integration | Service/database and referential-integrity report |
| Authorization | Positive/negative role and scope matrix |
| Workflow | End-to-end lifecycle acceptance |
| Provenance | Source/version/time traceability samples |
| Security | Scan results, defects and retests |
| Resilience | Dated restore/recovery report |
| Accessibility/usability | User acceptance findings |
| Regression | Automated test history |
| Independent assurance | Signed review of controls and evidence |

## Mandatory acceptance criteria
No audit authorization without valid authority and approved scope; no access outside assigned scope; source connectors read-only by default; attributable event history; evidence provenance and limitations preserved; findings and responses retained; actions distinguish proposal/approval/implementation; closure requires independent verification or authorised residual-risk decision; reports accurately label evidence status; AI findings require human review; backup restore demonstrated; critical/high security defects resolved and retested before pilot.

## Release gates
R0 design review; R1 build authorization; R2 reproducible development baseline; R3 MVP workflow/authorization acceptance; R4 source-specific integration approval; R5 independent security acceptance; R6 pilot authorization; R7 pilot acceptance; R8 separate operational activation. All gates currently pending.

## Stop conditions
Immediately suspend affected work for suspected source modification, credential exposure, unauthorized disclosure, cross-scope access or evidence tampering. Critical/high privilege or scope defects block release. Record severity, remediation and retest.

## Current state
Architecture/schema/security/build plans are draft documents. Application code, database, connectors, security testing, pilot and operational activation are not complete or claimed.

**Next actions:** competent review; resolve comments; approve architecture/data/security controls; assign technical ownership; issue a separate build authorization before implementation.
