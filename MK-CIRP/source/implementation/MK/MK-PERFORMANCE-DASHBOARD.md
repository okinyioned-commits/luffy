# MK SYSTEM — Portfolio Performance Dashboard Specification

**Document ID:** MK-IMP-KPI-001 | **Version:** 0.1.0-draft  
**Status:** KPI proposal — no live measurements have been supplied or independently verified

## Dashboard rules

Show counts with denominators, evidence cut-off, source link, reporting owner and last verification date. Missing data is “Not reported”, not zero. Targets below are proposed acceptance goals and require approval.

| KPI | Definition | Proposed target | Evidence source |
|---|---|---:|---|
| Identity reconciliation | Systems with confirmed canonical ID and historical lineage / 9 | 9/9 | Allocation register and system decisions |
| Authority evidence coverage | Systems with primary governing instrument and competence evidence / 9 | 9/9 or explicit blocked status | Authority register |
| Division status clarity | Divisions classified proposed/approved/active with evidence / all listed divisions | 100% classified | Ratified schedules and activation decisions |
| Register readiness | Required registers tested and accepted / required registers | 100% | Register test reports |
| SOP coverage | Approved required procedures / procedures identified | 100% | Procedure library |
| Workflow test pass rate | Passed test cases / executed test cases | ≥95%, with zero unresolved critical defects | Test log |
| Critical security closure | Critical security findings closed and verified / critical findings | 100% before production | Security audit |
| Backup restore success | Successful restore tests / scheduled restore tests | 100% | Restore test evidence |
| Corrective action closure | Verified closed actions / actions due for closure | Report actual; target set per approved plan | Rectification register |
| Research traceability | Sampled material claims with valid source trace / claims sampled | 100% for publication-ready outputs | Research QA reports |
| Project reporting coverage | Active projects with current evidence-backed status / active projects | 100% | Project register |
| Cross-system agreement coverage | Active cross-system dependencies with documented agreement / active dependencies | 100% | Dependency register |
| Acceptance coverage | Systems with competent operational acceptance / systems seeking acceptance | Report actual; no assumed target date | Acceptance decisions |

## Reporting status

Current numerical performance: **Not assessed in this draft.** Do not calculate a portfolio score from incomplete or mixed-status evidence. Report each system separately and identify unverified, not applicable and blocked cases.

## Proposed review cadence

Monthly, subject to adoption. Critical security, authority, safety or data incidents should follow the applicable immediate escalation procedure rather than wait for the monthly report.

## KPI change control

Each KPI requires an approved definition, numerator, denominator, exclusions, data owner, source, calculation date, reviewer and target approval. Changes to definitions must be versioned; historical values must not be silently recalculated.
