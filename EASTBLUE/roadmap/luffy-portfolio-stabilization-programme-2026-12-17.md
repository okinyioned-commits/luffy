# Luffy Portfolio Stabilization Programme

**Programme ID:** EB-PLAN-LUFFY-STAB-001  
**Version:** 1.0.0  
**Date:** 17 December 2026  
**Authority:** East Blue — Luffy-local governance, coordination, supervision and core-system authorization  
**Baseline:** [Luffy Portfolio Stabilization Audit](../audits/luffy-portfolio-stabilization-baseline-2026-12-17.md)  
**Programme status:** APPROVED FOR CONTROLLED PLANNING; implementation and system acceptance remain evidence-gated.

## 1. Objective

Stabilize every package represented in Luffy and establish a verifiable path from documentary presence to a complete, secure, tested and accepted system where the relevant source authority authorizes it.

“Full system” means that the relevant system has:
- verified identity, canonical source and accountable owner;
- a valid mandate and current governing instruments;
- complete, provenance-verified contents and controlled versioning;
- named custodians and approved decision/delegation procedures;
- defined architecture, interfaces, dependencies and data boundaries;
- documented workflows, registers and records;
- implemented code/services where applicable;
- reproducible tests and recorded results;
- security, privacy, rights and continuity controls;
- release, rollback and incident procedures;
- independent verification and explicit operational acceptance.

A package that is documentary-only, unapproved, unstaffed, untested or not deployed must retain that status. No status is upgraded by a Git commit alone.

## 2. Governance rules

1. East Blue is the Governor, Master Coordinator, Supervisor and Core System Authorizer for Luffy-local matters only.
2. East Blue cannot amend JK, MJ or another independent system's constitution, appoint its officers, or assume its source authority.
3. JK and MJ source repositories remain canonical for their respective systems unless their own competent authorities decide otherwise.
4. RAID111 remains the authoritative source of record for MK and MK-CIRP. The Luffy `MK-CIRP/` folder is preservation/reference-only under the current Luffy boundary. It is not admitted as an operational system and creates no MK government, audit office, staff, jurisdiction or compulsory access in Luffy.
5. No external source repository is changed as part of this Luffy programme without the relevant owner authorization and a separately scoped change.
6. No production credentials, private keys, passwords or restricted records are placed in repository documentation.
7. Luffy's public visibility is not silently changed. Public-release, privacy, rights and security review must precede any decision to retain or publish restricted content.

## 3. Workstreams and exit criteria

### WS0 — Baseline and configuration control
**Owner:** East Blue / Luffy repository owner  
**Actions:** Maintain the recursive tree inventory; correct stale counts; record branch/head, source refs, file hashes, system disposition, open findings and change history.  
**Exit evidence:** Current inventory; audit report; unique system IDs; provenance records; change-control log.

### WS1 — East Blue governance completion
**Owner:** East Blue; repository owner for GitHub settings  
**Actions:** Confirm custodians and alternates; formalize decision and exception procedures; complete risk and corrective-action registers; establish periodic review; define independent assurance; review branch protection, required checks, permissions, backup/restore and incident handling.  
**Exit evidence:** Named custodian/authority records; approved procedures; branch rules and permissions evidence; successful restore test; review minutes and closed findings.  
**Constraint:** GitHub repository settings are not changed by this plan without explicit owner configuration approval.

### WS2 — JK stabilization
**Owner:** JK System Owner in JK's canonical repository; East Blue only for Luffy-local mirror controls  
**Actions:**
1. Resolve the Constitution V2.0 internal ratification wording conflict in the canonical JK source through JK's own authority.
2. Confirm the canonical source head and publish a versioned mirror manifest with source/destination blob hashes.
3. Complete the 18-division activation register; keep all unstaffed divisions Designed/Proposed.
4. Complete named appointments/delegations, conflict declarations, resources and reporting controls only through JK decisions.
5. Complete source-authentication, research-analysis, transferability, academic-level, ethics/rights, independent review and feasibility quality gates.
6. Select one owner-authorized pilot; test the end-to-end workflow; close findings; record the System Owner's operational acceptance decision.
**Exit evidence:** Resolved constitutional record; complete provenance manifest; current registers; valid appointments/delegations; controlled pilot dossier; independent review; owner acceptance.  
**Luffy disposition:** Documentary mirror only unless JK separately authorizes a scoped Luffy interface and East Blue separately admits that interface.

### WS3 — MJ stabilization
**Owner:** MJ System Owner in MJ's canonical repository; East Blue for Luffy-local admission  
**Actions:**
1. Reconcile all 44 source-tree entries against the six-file Luffy package.
2. Record exact source commit, destination paths, hashes, omissions, duplicates and rights restrictions.
3. Obtain MJ-owner request/consent for the proposed Luffy use and define the minimum interface.
4. Run unit tests and record results; test API behavior locally in a controlled environment.
5. Keep write routes disabled until server-side authentication, role/entitlement checks, rights evidence, request validation, reviewer-attributed audit controls and abuse controls pass review.
6. Complete privacy, data-retention, licensing, security, backup and recovery tests.
7. Submit an East Blue admission decision only after evidence is complete; operational acceptance is a separate later decision.
**Exit evidence:** Source-to-target manifest; test logs; interface/data-flow specification; security and privacy review; owner authorization; East Blue admission decision; separate acceptance record.

### WS4 — MK-CIRP boundary and provenance stabilization
**Owner:** RAID111/MK competent authority for MK matters; East Blue for Luffy repository disposition  
**Actions:**
1. Retain `MK-CIRP/` as a non-authoritative draft/reference copy only.
2. Preserve all draft labels and original provenance; do not treat copied material as approval, appointment, audit authority or operational activation.
3. Record the conflict between the package's “canonical destination” migration language and Luffy's preservation-only disposition.
4. Refer the conflict to the competent MK authority and repository owner; do not resolve it by changing MK instruments or asserting East Blue authority over MK.
5. Keep constitutional instruments, MK government and reserved powers out of Luffy.
**Exit evidence:** Written source-authority disposition; corrected source-controlled destination statement where authorized; verified reference-copy manifest; explicit Luffy HOLD/preservation decision.  
**Prohibited:** No MK-CIRP operational service, audit office, staffing, compulsory access or MK governance is established in Luffy by this programme.

### WS5 — Placeholder and missing-system resolution
**Owner:** Proposer/source owner; East Blue for Luffy admission  
**Packages:** `bot-program/`, `Curriculum-work-space-/`, CSC and MKCSP.  
**Actions:** Identify owner and canonical source; define purpose and boundaries; obtain complete source inventory and licence/rights evidence; establish whether the package is a system, supporting artifact or retired placeholder; submit a separate admission proposal if Luffy use is intended.  
**Exit evidence:** Verified source and owner; complete manifest; scope/authority statement; rights/security review; East Blue decision.  
**Hold rule:** No system status is inferred from a folder name or README mention.

### WS6 — Repository security, continuity and release controls
**Owner:** Luffy repository owner, supported by East Blue  
**Actions:** Review public visibility and all published files/history; scan for secrets and restricted data; review licence/copyright/privacy; set branch protection and required status checks; require reviewed changes; document release tagging, rollback, incident response, backup and restore.  
**Exit evidence:** Approved security/visibility decision; scan results and remediation; branch rules; permissions review; restore evidence; release and rollback drill.  
**Constraint:** Do not change repository visibility, rewrite history or delete content without explicit owner approval and a recovery plan.

### WS7 — System testing and controlled integration
**Owner:** Each source-system owner for its system; East Blue for Luffy-local interface admission  
**Actions:** Define per-system test suites; validate static documents separately from application behavior; use mock/test data; specify API contracts, authentication, authorization, error handling, data minimization and audit events; test failure isolation and rollback.  
**Exit evidence:** Reproducible test runs; security test report; interface contract; data-flow map; integration test evidence; unresolved-risk register; independent verification.

## 4. Portfolio stage gates

| Gate | Description | Acceptance evidence |
|---|---|---|
| G0 — Inventoried | Every Luffy path and proposed system classified | Recursive tree, complete manifest, owner/source mapping |
| G1 — Authority verified | Competent owner and reserved powers identified | Canonical constitution/mandate, owner decision, scope |
| G2 — Provenance complete | Contents and history reconciled | Source/destination comparison, hashes, exclusions |
| G3 — Governance ready | Custodians, decision rights and controls established | Appointments/delegations, procedures, risk/records controls |
| G4 — Technical ready | Architecture and security controls implemented | Interface specs, threat model, access review, backup/restore |
| G5 — Tested | Unit, integration, security and acceptance tests executed | Reproducible logs, defects and retest records |
| G6 — Independently verified | Evidence reviewed by a competent reviewer | Signed/attributed assurance report and closed critical findings |
| G7 — Operationally accepted | Competent owner authorizes operation | Explicit acceptance decision, scope, effective date, support and rollback |

No system skips a gate. Not every package requires a runtime deployment; documentary/reference packages can be accepted only for their explicitly bounded documentary purpose.

## 5. Initial priority order

1. **Immediate control:** correct inventory; preserve authority boundaries; resolve public-release and branch-protection risks through owner review.
2. **JK:** refer the constitutional wording conflict to JK owner; complete provenance and readiness evidence without editing JK source.
3. **MJ:** complete source-to-target reconciliation and safe test evidence; retain deferred admission until owner and security gates pass.
4. **MK-CIRP:** maintain reference-only HOLD; reconcile migration wording through competent MK authority.
5. **Placeholders/missing systems:** obtain source identity and owner submissions before any copy or admission.
6. **Integration:** approve only narrowly scoped interfaces after system-level testing and independent review.

## 6. Reporting requirements

Every workstream update must state:
- current status: NOT STARTED / IN PROGRESS / BLOCKED / EVIDENCE SUBMITTED / ACCEPTED / CLOSED;
- accountable owner and competent approving authority;
- exact repository, branch, commit and affected paths;
- evidence links and test results;
- unresolved risks, dependencies and exceptions;
- next action and review date.

A green documentary validator must never be reported as runtime readiness. “Full system” is reserved for a package that has passed all applicable gates and has a competent owner's explicit acceptance record.

## 7. Current programme baseline

At programme creation:
- Luffy recursive tree: 160 entries; 119 files; 41 directories/tree entries.
- Latest observed root East Blue workflow: run `50117561943`, completed successfully against head `541ac4cc01a617b81845172491dee9691a851297`.
- Luffy `main`: branch protection reported disabled.
- Repository visibility: public.
- JK: 30 files mirrored; independent source authority retained; operational acceptance not established.
- MJ: six local files versus 44 source-tree entries; admission deferred.
- MK-CIRP: 36 files; draft/reference HOLD only.
- `bot-program`: one LICENSE file.
- `Curriculum-work-space-`: two files.
- CSC and MKCSP: no separate top-level packages in the observed tree.

**Programme conclusion:** Luffy portfolio stabilization is initiated and documented. The portfolio is not yet fully implemented, integrated, tested or operationally accepted.
