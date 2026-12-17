# MATRIX 5 — Technical Research Verification Pack

**Pack ID:** EB-VP-M5-001  
**Historical record:** CODE-002 / CODE 002  
**Status:** Draft scoping instrument; not an approved technical duty catalogue

## 1. Documentary baseline

The MK allocation register maps MATRIX 5 to historical CODE-002. The local README records technical and IT research, AI and emerging technologies, software/application development, research platforms, games, data analysis and technical architecture. The inventory baseline records a Version 8.0 framework and Sections 79–118, while deployment, current runtime, primary division register and duty test evidence remain unverified. It also notes a Section 78 label discrepancy and Section 43 attribution issue requiring source-owner reconciliation.

## 2. Proposed verification domains (not official duty IDs)

- **EB-M5-TD-01 — Technical research provenance:** verify requirements, source documents, benchmark/data versions, date, reproducibility and limitations.
- **EB-M5-TD-02 — Architecture and design integrity:** trace stated requirements to components, interfaces, dependencies, threat assumptions and design decisions.
- **EB-M5-TD-03 — Software quality:** for an authorized build, verify reproducible build instructions, tests, error handling, documented limitations and version identity.
- **EB-M5-TD-04 — Data and analytical quality:** verify schema, lineage, transformations, validation rules and repeatability of material analysis.
- **EB-M5-TD-05 — Security and permissions:** verify least-privilege model, secrets handling, input validation, dependency review, logging and authorization controls.
- **EB-M5-TD-06 — Deployment and operations:** verify approved environment, build/release provenance, monitoring, backup/recovery and incident process only where deployment is claimed.
- **EB-M5-TD-07 — Technical output acceptance:** verify delivery, test report, version and explicit receiving-party acceptance.

## 3. Suggested evidence set

Current charter and technical mandate; canonical Version 8.0 source and amendments; section/division catalogue; decision history for disputed section labels/attribution; requirements; architecture; source repository; build/test reports; dependency inventory; threat/security review; deployment and runtime telemetry; incident and recovery records; handover/acceptance.

## 4. Proposed test cases

| Test | Method | Expected evidence / acceptance |
|---|---|---|
| M5-T01 | Document and version provenance review | Each material component maps to an authoritative source/version and accountable maintainer |
| M5-T02 | Requirements-to-design trace | Selected requirements link to design elements, tests and known limitations |
| M5-T03 | Reproducible non-production build/test | Approved build instructions reproduce the recorded version and authorized tests |
| M5-T04 | Synthetic security-control test | Expected access is allowed and unauthorized access is denied; no secrets exposed |
| M5-T05 | Deployment claim verification | Named environment and build match current deployment/telemetry evidence; otherwise status stays UNKNOWN |
| M5-T06 | Output handover review | Receiver, version, tested functionality, defects and acceptance decision recorded |

No execution, penetration test, deployment, credential use, live data test or production modification is authorized by this document. These need separate MATRIX 5 approval and a named safe environment.

## 5. Known gaps and corrective priorities

1. Confirm authoritative charter, version lineage and exact divisions.
2. Reconcile the Section 78 and Section 43 documentary discrepancies.
3. Obtain approved technical duties and measurable acceptance criteria.
4. Verify whether any software is deployed; do not infer this from framework completeness.
5. Build reproducible test evidence and project acceptance receipts.

## 6. Completion gate

MATRIX 5 confirms authority, source versions, duty catalogue, permitted test scope and environment. Security-sensitive checks receive separate authorization. Until evidenced: **RUNTIME UNKNOWN / DUTIES NOT TESTED / DEPLOYMENT NOT VERIFIED**.
