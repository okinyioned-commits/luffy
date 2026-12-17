# Source Repository Inspection — BOT PROGRAM and JK
**Inspection date:** 2026-12-17  
**Method:** Read-only GitHub branch metadata, recursive Git tree inspection, selected README/governance/status documents, and Git blob identity comparison.  
**Source repositories modified:** None.

## 1. BOT PROGRAM — `obedokinyi168-lgtm/code2-unified-intelligence-workbench-and-set`
- Default branch: `main`; head `f82327ccc2a4e0407e1534f7c2071404c03a3788`.
- Tree SHA: `16dd9248d088d4e26e5ca1b158dbe06cc462cf90`; recursive tree contains 125 entries; `truncated=false`.
- README identifies BOT PROGRAM as a software platform supporting MATRIX 1, JOSE and OBE; it expressly says the platform is not an institutional authority and originating systems retain mandates and approval powers.
- The repository contains a Next.js/TypeScript application, Supabase integration documentation, CI workflow, and a substantial `docs/MK/` directory containing copied MK governance and MK-CIRP documents.
- The MK Constitution file `docs/MK/CONSTITUTION_V1.0_RATIFIED.md` has the same Git blob SHA as the corresponding RAID111 file: `a16d3a818d0e7b79ef222dc53713b646223cd46e`. This establishes byte-identical content at the inspected heads for that file.
- The copied `docs/MK/MK_CIRP_IMPLEMENTATION_ROADMAP_V1.0.md` does **not** have the same blob SHA as RAID111's corresponding roadmap (BOT PROGRAM: `bb6012172a0f9a9665fe823ce46ae67dfd8238dd`; RAID111: `0ed9313d082e358e6a6c4e6bdc4001ca7d56c159`). The copy is therefore divergent and must not be treated as the current MK-CIRP source of record without a controlled reconciliation.
- BOT PROGRAM README/status records describe 19 public Supabase tables with RLS enabled, 17 registered agents all disabled, no agent runs, and no active role assignments. Its task API is described as governed queue intake, not agent execution. These are repository-recorded claims; this inspection did not independently query the live Supabase or Vercel services.
- Outstanding gates in the status document include controlled live authentication testing, multi-user/RLS tests, authorised runtime integrations, approval/document-custody workflows, monitoring and mobile packaging.
- Branch metadata reports `protected=false` for `main`.

## 2. JK — `obedokinyi168-lgtm/curriculum-matrix-`
- Default branch: `main`; head `3812d93fea012cbeca65843492c13e5feb171542`.
- Tree SHA: `e657c0683cc263601c54e7c4a1081f101a7d3201`; recursive tree contains 125 entries; `truncated=false`.
- README and owner decision JK-OWNER-DEC-2026-12-17-001 identify JK as the canonical independent system, formerly MATRIX 9. JK Constitution V2.0 and the Independence and Establishment Charter V2.0 are adopted effective 2026-12-17.
- JK-OWNER-DEC-2026-12-17-003 adopts the internal Stage 2 governance/operations and Stage 3 research-intelligence framework and repository standards. Adoption is internal to JK and does not amend MK instruments or give JK authority over MK.
- The owner decision expressly states JK is not a university, degree-awarding body, accreditation body or regulator. It does not certify staffing, operational resources, security testing, backup/restore, end-to-end pilot testing or operational acceptance.
- The adoption decision records 18 divisions designed and zero activated. The system remains **CONTROLLED ESTABLISHMENT / NOT YET OPERATIONALLY ACCEPTED**.
- Readiness gates include ten UCS file-by-file provenance audits, institution-specific programme/course verification, qualified appointments and division activation, repository access/branch protection review, backup/restore testing, an end-to-end pilot and separate operational acceptance.
- Branch metadata reports `protected=false` for `main`.

## 3. Cross-repository findings and controls
1. **BOT PROGRAM is not a substitute for RAID111.** It contains copies of MK documents, but its own README defines it as software rather than institutional authority. RAID111 remains MK-CIRP's repository of record.
2. **Divergent MK-CIRP copy requires reconciliation.** The BOT PROGRAM roadmap blob differs from RAID111's canonical roadmap. Do not overwrite either file or promote the BOT copy. Reconcile version, provenance and owner authority before any synchronization.
3. **JK remains independent.** Do not place JK under East Blue, MK or Luffy. Any exchange is voluntary, scoped and non-subordinating, and must preserve JK's canonical repository and source authority.
4. **No migration is certified.** No file-tree transfer, provenance reconciliation, interface acceptance or rollback test was performed.
5. **Security follow-up:** branch protection was reported disabled on all three inspected `main` branches (RAID111, BOT PROGRAM and JK). This is a configuration observation, not a full security assessment.

## 4. Evidence limits
This is a repository-tree, selected-document and Git-blob inspection. BOT PROGRAM live infrastructure statements were not independently verified against Supabase or Vercel. No source code was executed, no tests were run, and no repository security assessment, complete provenance audit or migration was performed.
