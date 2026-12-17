# Luffy System and Repository Component Inventory

**Register ID:** EB-REG-LUFFY-INV-001  
**Version:** 1.0.0  
**Authority:** East Blue, Governor, Master Coordinator, Supervisor and Core System Authorizer for Luffy  
**Evidence cut-off:** 17 December 2026  
**Source:** Recursive Git tree of `okinyioned-commits/luffy`, branch `main`; 160 tree entries (119 files and 41 directory entries), not truncated.  
**Status:** Repository inventory verified; constituent-system admission and operational status remain evidence-gated.

## 1. Inventory principles

This register records what is present in the Luffy repository. Presence is not proof of source ownership, constitutional authority, migration completeness, integration, execution, deployment, testing, or acceptance. Unknown facts remain UNKNOWN / NOT VERIFIED. East Blue governs Luffy-local admission and integration decisions; it does not acquire authority over external repositories or rewrite a constituent system's own constitution.

## 2. Repository-level inventory

| Component | Repository path | Classification | Current Luffy disposition | Evidence / next action |
|---|---|---|---|---|
| EASTBLUE | `EASTBLUE/` | Luffy governance authority and governance package | Governing charter v1.1.0 and register present; repository-level ratification recorded | Implement custodians, decision log, branch controls, periodic review and operational acceptance |
| LUFFY host | Repository root | Central host / integration repository | Host role recorded; no evidence that every planned constituent system is integrated | Maintain system catalogue, shared interfaces, source provenance and release evidence |
| MJ | `MJ/` | Independent constituent-system reference/application package | Six files present in Luffy; canonical MJ source tree previously inspected at 44 entries. Admission remains DEFERRED — NOT AUTHORIZED | Complete source-to-target comparison, obtain MJ-owner-scoped request/consent, define interface, run tests and security/privacy review, then issue a separate East Blue decision |
| JK | `JK/` | Independent-system documentary reference mirror | 30 files present; JK canonical repository remains authoritative; mirror is not admission, activation or operational integration | Preserve mirror and source hashes; refer Constitution V2.0 wording conflict to JK owner; do not amend JK source; require JK-owned readiness and acceptance evidence |\n| MK-CIRP | `MK-CIRP/` | Preserved documentary/reference copy | 36 files present; draft/reference HOLD only. RAID111 remains MK/MK-CIRP source of record under current Luffy boundary; no MK governance is seeded here | Preserve provenance and draft labels. Reconcile conflicting “canonical destination” wording with competent MK authority; no Luffy operational admission or audit service |
| Curriculum workspace | `Curriculum-work-space-/` | Unclassified workspace / placeholder | README names JK, MJ, East Blue and MKCSP, but the directory contains only README and LICENSE in this inventory. No system admission or authority inferred | Hold classification pending provenance, scope, owner, permissions, and explicit separation of independent systems |
| EASTBLUE support | `EASTBLUE-support/` | Governance support and legacy automation assets | Contains legacy nested workflow and validator; root workflow is the active repository-discovered workflow | Keep legacy assets clearly labelled or retire by separate reviewed change; root workflow has a passing run |
| Governance automation | `.github/workflows/`, `scripts/` | Luffy-local automation | Root East Blue workflow and validator present; latest observed run passed | Keep workflow read-only and evidence-limited; add branch protection only after owner approval |
| bot-program | `bot-program/` | Unclassified ancillary package | Inventory shows LICENSE only; no operational system established | No authorization or execution claim; classify only after contents and provenance are verified |
| Curriculum license | `Curriculum-work-space-/LICENSE` | Legal/documentation artifact | Present; scope and relationship to workspace content not independently reviewed | Review license provenance before reuse or distribution |

## 3. Explicitly absent / not established

The current recursive Luffy tree contains separate top-level packages for JK and MJ. It does not contain separate top-level CSC or MKCSP packages. Mentions of those names in the curriculum workspace README do not establish presence, migration, ownership or authority. This is a Luffy repository tree inventory, not a complete scan of all GitHub repositories or accounts.

## 4. Status by dimension

| Dimension | Current finding |
|---|---|
| Repository presence | Verified for the paths listed above |
| Source provenance | Partially documented; independent source verification remains pending |
| Constituent-system admission | No new admissions issued by this inventory |
| Cross-system integration | Not established by directory presence |
| Runtime / deployment | UNKNOWN unless separate execution evidence exists |
| Security and privacy acceptance | Not established by this inventory |
| Operational acceptance | Not established for constituent packages |
| East Blue governance workflow | Documentary validator passed in GitHub Actions run 50097913183 |

## 5. Required action sequence

1. Obtain and verify source repository references and competent source-owner contacts for each proposed constituent system.
2. Require each proposer to submit the system authorization decision template.
3. Review constitutional compatibility, scope, data access, interfaces, security, dependencies, test evidence and rollback.
4. Record APPROVE, CONDITIONAL, DEFER, REJECT or HOLD in the decision log; no implicit approvals.
5. Only after an approval, coordinate a scoped implementation through reviewed pull requests and separately verify it.
6. Preserve independent systems and source repositories; do not claim a migration or transfer without complete tree comparison and source-owner authorization.

## 6. Review note

This inventory is a snapshot of the Luffy repository only. It must be updated after every material migration, admission, integration, retirement or repository restructuring. The inventory does not itself authorize access to external repositories or any operational change.

## 7. Portfolio-level companion register

The account-accessible GitHub portfolio snapshot is maintained separately in `EASTBLUE/registers/github-account-wide-repository-register.md`. Its audit method and dated enumeration run are recorded in:

- `EASTBLUE/audits/github-account-wide-inventory-protocol.md`
- `EASTBLUE/audits/github-account-wide-inventory-run-2026-12-17.md`

These companion records do not change the scope of this document: this file remains the inventory of the Luffy repository itself. The portfolio register records 21 repositories returned for the two connected GitHub identities on 17 December 2026. Repository content inspection, provenance verification, migration comparison, admission and operational acceptance remain separate evidence-gated activities.


## Source repository inspection — 17 December 2026

- Read-only RAID111 and MJ repository inspection recorded in [Source Repository Inspection](../audits/source-repository-inspection-2026-12-17.md).
- RAID111: 596-entry recursive tree inspected; MK and MK-CIRP remain in RAID111. MK-CIRP implementation remains stage-gated and not operational.
- MJ: 44-entry recursive tree inspected; MJ Constitution V1.0 is ratified and independent. Prototype code is committed but tests are not recorded as run; no production deployment or operational acceptance is established.
- No source repository was modified and no migration or admission was certified.


## BOT PROGRAM and JK source inspection — 17 December 2026

- Read-only findings recorded in [BOT PROGRAM and JK Source Repository Inspection](../audits/source-repository-inspection-bot-program-jk-2026-12-17.md).
- BOT PROGRAM: 125-entry tree. It is a software platform, not an institutional authority. Its copied MK Constitution blob matches RAID111 exactly, but its copied MK-CIRP roadmap differs from RAID111's canonical blob and requires provenance/version reconciliation.
- JK: 125-entry tree. JK V2.0 is adopted as its independent internal framework; 18 divisions are designed and 0 activated. JK remains controlled establishment / not operationally accepted.
- No source repository was modified; no migration or admission was certified. Branch metadata reported protection disabled on the inspected main branches.


## Additional source repository triage — 17 December 2026

- Read-only triage recorded in [bot-program and Curriculum-work-space- repository review](../audits/source-repository-triage-bot-program-curriculum-workspace-2026-12-17.md).
- `bot-program`: 1 tree entry (LICENSE only). `Curriculum-work-space-`: 2 entries (LICENSE and a one-line README describing systems). Neither contains sufficient system content or provenance to support migration/admission.
- No source repository was modified; both remain unclassified/content-insufficient pending further evidence.


## JK framework reference integration — 17 December 2026

- JK's adopted Version 2.0 constitutional, governance, operational, research-intelligence, records and implementation frameworks are mirrored under [JK/](../../JK/README.md).
- Integration audit: [JK Framework Reference Integration Audit](../audits/jk-framework-reference-integration-2026-12-17.md).
- Target tree verification found 30 files under `JK/` (29 source-matched framework/reference documents plus the local README). Six Version 2.0 source documents were already present with matching blob SHAs; 23 further source documents were added.
- This is a documentary reference mirror only. JK's canonical repository and independent authority remain unchanged. East Blue's authority is limited to Luffy-local review; admission and operational acceptance remain pending.


## Portfolio stabilization baseline correction — 17 December 2026

A fresh recursive tree at Luffy main head `541ac4cc01a617b81845172491dee9691a851297` returned 160 entries: 119 files and 41 directory entries, not truncated. File counts by package: EASTBLUE 38; JK 30; MJ 6; MK-CIRP 36; Curriculum-work-space- 2; bot-program 1; EASTBLUE-support 2; root .github/scripts 2; root README/LICENSE 2. Directory entries are excluded from these file counts.

The portfolio baseline and remediation findings are recorded in [Luffy Portfolio Stabilization Audit](../audits/luffy-portfolio-stabilization-baseline-2026-12-17.md), with implementation gates in [Luffy Portfolio Stabilization Programme](../roadmap/luffy-portfolio-stabilization-programme-2026-12-17.md).

Current critical controls:
- JK remains an independent documentary mirror; its Constitution V2.0 contains an internal ratification-status wording conflict referred to JK's own authority.
- MJ remains a partial package with Luffy admission deferred.
- MK-CIRP remains draft/reference-only in Luffy; RAID111 remains the source of record. A conflict between package migration-direction wording and the Luffy preservation-only disposition is open for competent-authority reconciliation.
- Luffy main branch protection is disabled; repository visibility is public. Owner-led security, rights, privacy and branch-control review is required.
- The latest observed root East Blue documentary workflow passed (run 50117561943); this is not runtime or operational acceptance evidence.
