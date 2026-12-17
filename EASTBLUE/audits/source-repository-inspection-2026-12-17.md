# Source Repository Inspection — RAID111 and MJ
**Inspection date:** 2026-12-17  
**Method:** Read-only GitHub branch metadata, recursive Git tree inspection, and selected controlling-document review.  
**Destination:** Luffy / EASTBLUE audit records.  
**Source repositories modified:** None.

## 1. RAID111 — `obedokinyi168-lgtm/Raid111`
- Default branch inspected: `main`.
- Branch head: `eef41336e62dfa61340a386946b72f23223c4445`.
- Tree SHA: `53e20b1df948242d50d4d9cf678b19a29925176b`.
- Recursive tree: 596 entries; `truncated=false`.
- Main README identifies RAID111 as the source-of-record environment for MK SYSTEM, MATRIX 1–8, JOSE and OBE functions.
- README's owner scope decision dated 2026-12-17 explicitly places MJ and JK outside RAID111's current institutional scope. Their independent repositories and governance remain separate.
- RAID111 contains MK Constitution V1.0, marked formally ratified, and extensive MK governance, constituent-system, research and audit documentation.
- MK-CIRP implementation roadmap identifies RAID111 as repository of record. It records framework revision and division mandates as drafts awaiting approval; live registers, technical application, testing/pilot, baseline audits, rectification and operational activation remain open gates.
- The RAID111 tree contains substantial MK-CIRP documentation, including framework/implementation records and audit templates. Presence of documents does not mean the application is built or the programme is operational.
- Branch API reports `protected=false` for `main`; branch protection was not enabled in the returned branch metadata.

## 2. MJ — `obedokinyi168-lgtm/MJ`
- Default branch inspected: `main`.
- Branch head: `ed1009b9dac00d8bb4a31f53cfdbf811bf1ad80a`.
- Tree SHA: `03e390c824f87d7bc5f4d3791c411ec3d7245c38`.
- Recursive tree: 44 entries; `truncated=false`.
- MJ Constitution V1.0 and decision MJ-CONST-RAT-001 record formal ratification on 2026-12-16 and constitutional/operational independence from MK, JK and other external systems.
- MJ-REVIEW-001 approves the 18-division operational framework for staged implementation; it does not appoint personnel or approve production deployment.
- The repository contains a Python/SQLite prototype, local HTTP API and automated test file. The implementation-status register explicitly says code is committed but tests have not yet been run; the API has not been executed; source registry population, connectors, production security, production database, preservation service, deployment and operational acceptance remain incomplete.
- The application README says write routes are disabled and return 503 pending authentication, role/entitlement checks, rights evidence, validation and reviewer-attributed audit controls. It also states the prototype does not crawl or bypass third-party access controls.
- The latest inspected branch commit is a merge of a draft safety-containment correction PR. This is not evidence of a tested or production-ready service.
- Branch API reports `protected=false` for `main`; branch protection was not enabled in the returned branch metadata.

## 3. Governance and migration conclusions
1. **Do not move MK or MK-CIRP out of RAID111.** RAID111 remains MK-CIRP's repository of record. The Luffy copy, if any, remains a documentary reference only and does not acquire MK governance.
2. **Do not absorb MJ into Luffy or East Blue.** MJ's ratified constitution establishes its independence. Any future cooperation must be voluntary, scoped, documented and non-subordinating, with MJ source-owner approval.
3. **No migration is certified by this inspection.** No file-tree comparison, content transfer, provenance reconciliation, rights review, interface acceptance or rollback test was performed.
4. **Security follow-up:** review branch protection and repository access controls for both `main` branches. The inspected branch metadata reported protection disabled; this is a configuration observation, not a full security assessment.
5. **Next audit work:** inspect the remaining source repositories (starting with `code2-unified-intelligence-workbench-and-set` and `curriculum-matrix-`), then reconcile repository identities, system boundaries, duplicate/overlapping content and owner-authorized integration candidates.

## 4. Evidence limits
This is a repository-tree and selected-document inspection at the recorded branch heads. It is not a full source-code security review, legal rights audit, complete content-by-content provenance analysis, or operational test. Status statements about MJ execution and MK-CIRP stages are taken from the inspected repository's own status/roadmap records and have not been independently executed or tested here.
