# MK SYSTEM — Research Record Control Architecture

**Instrument ID:** MK-ARCH-RESEARCH-001  
**Version:** 1.1.0-draft-amendment
**Control date:** 15 December 2026  
**Status:** User-directed control design; submitted for repository review  
**Authoritative repository:** `obedokinyi168-lgtm/Raid111`  
**Default branch:** `main`

## 1. Purpose and controlling direction

This architecture establishes Raid111 as the central, authoritative repository for MK SYSTEM's research portfolio records and MK-led research outputs. Every research activity commissioned, directed, coordinated or conducted by MK must have a traceable record in Raid111. Research outputs are not considered repository-recorded until the relevant files or approved evidence references have been committed to Raid111 and their repository location has been verified.

The architecture implements the user's direction that all MK research be sent to GitHub repository Raid111. It is a repository control and handover policy; it does not claim that ChatGPT conversations, external applications or research platforms are automatically synchronised with GitHub.

## 2. Scope and ownership boundaries

### 2.1 Included

This control applies to:
- research directly conducted by MK;
- projects for which MK is the primary research commander or commissioning/coordinating authority;
- MK portfolio research, audits, system assessments and governance investigations;
- research work packages and deliverables produced by participating MATRIX systems under an authorised MK-led project;
- research commissioned for teaching, curriculum, policy, institutional intelligence, technical development or other MK portfolio purposes;
- research findings, source-verification work, data analysis, reports, teaching dossiers, curriculum proposals, technical specifications and decisions arising from such work.

### 2.2 System autonomy

The central repository is the authoritative MK portfolio record. It does not make MK the owner of every MATRIX's internal research. A MATRIX retains ownership and governance of its own internal records. Where a MATRIX contributes to an MK-led project, the project record must distinguish the MK project record from the contributing MATRIX's source artefacts and approvals.

MATRIX 9 remains a standalone, independently governed system with no formal institutional affiliation to MK. Its independent research is not automatically subject to this MK control architecture. MATRIX 9 work is included only where it voluntarily agrees to a specific, documented collaboration or where it is explicitly studying MK as an external research subject; such participation does not create affiliation, subordination, shared governance or automatic data transfer.

OBEJOSEMATRIX remains an independent service system. Its investigation or archival services require a documented request and handover under its own rules. Raid111's record of a request or handover does not itself establish OBE custody.

#### 2.3 Curriculum-repository work governed by JK

For curriculum research expressly assigned to JK / MATRIX 9 under the proposed M9-CON-001 Version 0.2.0 amendment, the authority and production roles are:

- **JK / MATRIX 9:** curriculum-repository governing and commissioning authority; defines the curriculum research scope, priorities, standards, review gates and internal acceptance decision.
- **MK:** principal research-production and evidence-verification partner; carries out source discovery, analysis, drafting, citation checking, quality checks and traceable repository handover within the scope assigned by JK.
- **Relevant UCS:** retains the separate institutional research workspace and validates the institution-specific record, source version and limitations.
- **RAID111 repository owner:** retains final technical and approval control over GitHub merges, deployments and external release.

For these scoped curriculum projects, MK is not the final curriculum-governance authority. JK acceptance is an internal repository decision only; it does not represent approval by a real-world university, regulator or awarding institution. This specific arrangement does not change MK's wider research mandate for non-curriculum work, transfer MATRIX 1–8 mandates, or imply that all MATRIX 9 research is automatically MK-controlled.

## 2.3 Repository rule

All MK-controlled research records shall be stored in Raid111. Use existing project/system paths where established. New projects must receive a unique research/project ID and a controlled folder under `projects/` or the relevant system workspace. Do not create parallel master repositories for the same MK research record without an approved migration decision.

## 3. Control principles

1. **One central record:** every MK research activity has one identifiable Raid111 record.
2. **Traceability:** every material finding links to its source evidence, method, date and project.
3. **Provenance:** preserve original source identity, version, issuer, access date and rights.
4. **Separation:** distinguish research activity, evidence verification, academic review, approval, implementation and operational acceptance.
5. **No fabricated evidence:** unknown or inaccessible evidence remains explicitly unknown.
6. **Preservation:** do not silently overwrite or delete prior outputs; use version history and change logs.
7. **Data protection:** do not commit secrets, credentials, unlawfully obtained data or sensitive personal data. Use a restricted approved location and record a non-sensitive reference where needed.
8. **Reviewability:** substantive research outputs are submitted through a branch and pull request where practicable.
9. **Accountability:** every project records its originating authority, accountable owner or pending designation, participating systems and acceptance responsibility.
10. **Continuity:** repository references are returned to the project record and used in subsequent MK work.

## 4. Mandatory research lifecycle gates

### Gate 0 — Commissioning and classification
Before substantive work, create a research intake record containing the research ID, project ID (if applicable), commissioning instruction, purpose, questions, scope, exclusions, originating/owning system, collaborators, intended outputs, sensitivity and approval status. If urgent work starts before intake can be completed, create a provisional record as soon as practicable and identify the exception.

### Gate 1 — Repository registration
Register the work in `registers/mk-research-output-register.md`. Assign a unique ID in the format `MK-RES-YYYY-NNN`. Link the existing project ID; do not invent a project ID if ownership or project status is unresolved. Create or identify the project folder and record the canonical path.

### Gate 2 — Research execution and evidence capture
During research, preserve search strategies, source/evidence registers, data provenance, methodology, analysis notes, calculations, code/notebooks where appropriate, source limitations, and material decisions. Record incremental deliverables in the project folder. Distinguish primary evidence from secondary analysis and unverified claims.

### Gate 3 — Quality and integrity review
Before a deliverable is treated as complete, check source authenticity, citation accuracy, methodological fit, calculations, data rights, privacy, research ethics, reproducibility, internal consistency, scope coverage and limitations. Record reviewer, review date, corrections and unresolved issues. If review has not occurred, label the output draft/unreviewed.

### Gate 4 — GitHub submission
Commit the research record and deliverables to a branch in Raid111. Open a pull request to `main` for substantive additions or changes, unless an approved project-specific workflow specifies another controlled route. The PR must identify the research ID, project ID, affected systems, source evidence, files added/changed, review status, sensitivity and outstanding limitations. Do not merge without the required approval.

### Gate 5 — Repository verification and handover
After the GitHub operation, verify the exact repository path, branch/commit or merged PR, file presence and readable content. Update the central research-output register with the verified reference. A tool call, attempted upload, draft response or unverified URL is not proof of repository submission. If upload fails, mark `handover_pending`, retain the work safely and retry; never report it as submitted.

### Gate 6 — Closeout and preservation
At closeout, record final deliverables, decisions, unresolved issues, follow-on actions, repository commit/PR references, review status, external approval requirements and archive location. Preserve earlier versions and superseded outputs. A research project may be completed as research while its proposed policy, curriculum or implementation remains unapproved.

## 5. Minimum record package

Every research activity must have, proportionate to its scale:
- research intake/brief and research ID;
- project and ownership classification;
- research questions, scope and methodology;
- search strategy and source/evidence register;
- data provenance and rights/ethics assessment where relevant;
- analysis and findings, including negative findings and uncertainty;
- citations and references;
- deliverables and their version/status;
- quality review and correction log;
- decisions, approval status and external dependencies;
- GitHub submission reference and verification date;
- closeout/next-action record.

A small factual research task may use a concise record, but it must still have an ID, question, sources, finding, limitations, status and Raid111 location.

## 6. Status model

Use separate fields for research progress, evidence confidence, approval and repository handover.

**Research status:** proposed, registered, in_progress, analysis_complete, under_review, completed, deferred, cancelled.

**Evidence status:** unverified, partially_verified, verified, conflicting, inaccessible.

**Approval status:** not_required, pending, proposed, approved, rejected, withdrawn, unknown.

**Repository status:** not_registered, registered, handover_pending, submitted_unverified, verified_in_branch, merged, archived.

Never infer approval or institutional acceptance from a GitHub commit or merge.

## 7. Repository structure and naming

Recommended structure:

```text
Raid111/
  governance/
    mk-research-record-control-architecture.md
    mk-research-submission-and-publication-procedure.md
  registers/
    mk-research-output-register.md
  templates/
    mk-research-intake-and-output-template.md
  schemas/
    mk-research-record-metadata-schema.yaml
  projects/
    <project-id>/
      README.md
      research/
      evidence/
      analysis/
      deliverables/
      decisions/
      reviews/
```

Use stable filenames with project/research ID, topic, deliverable type and version/date where helpful. Keep original files intact; store derived analysis separately. Large or restricted artefacts may remain in a controlled storage location if rights or size prevent repository storage; Raid111 must still contain a non-sensitive metadata record and a stable authorised reference.

## 8. Roles and accountability

- **MK research coordinator:** ensures registration, project routing, repository submission and portfolio reporting within authorised scope.
- **Originating/owning MATRIX:** validates its own contribution, source records and internal status.
- **Project lead:** coordinates the research package and deliverables once validly designated; otherwise record `not_designated`.
- **Researcher/analyst:** preserves methods, sources, evidence and limitations.
- **Reviewer:** conducts documented quality review; reviewer independence and competence should be proportionate to risk.
- **Repository maintainer:** checks structure, provenance, access classification and version history.
- **Approving authority:** approves only matters within its evidenced competence. Do not infer this role from repository access or a job title.

No person is appointed by this document.

## 9. Exceptions and restricted material

Where material cannot lawfully or safely be stored in Raid111, store a redacted record, evidence description, custodian, access basis, controlled location reference, checksum where appropriate and reason for restriction. Never place passwords, access tokens, private keys or sensitive personal data in GitHub. A missing attachment must be reported as a gap, not silently represented as complete.

## 10. Implementation and limitations

This architecture is implemented as a documented control package once approved through the repository's change-control process. It does not, by itself, create an automatic connector between ChatGPT, external research platforms and GitHub. Each research task must use a verified handover step. A future API/automation integration would require separate technical design, credential security, permission scoping, tests and explicit deployment approval.

## 11. Review

Review after the first ten research records or first completed monthly portfolio cycle, whichever occurs first. Review sooner if repository structure, system autonomy, privacy requirements or MK governance authority changes.
