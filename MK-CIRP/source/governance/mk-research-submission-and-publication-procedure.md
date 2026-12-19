# MK SYSTEM — Research Submission and Publication Procedure

**Procedure ID:** MK-PROC-RESEARCH-SUBMIT-001  
**Version:** 1.1.0-draft-amendment
**Status:** User-directed operating procedure submitted for review  
**Applies to:** MK-led research and MK-controlled portfolio work  
**Repository:** `obedokinyi168-lgtm/Raid111`

## 1. Mandatory rule

No MK-led research output is complete for MK portfolio purposes until its record and deliverable, or a controlled reference to a restricted/oversized deliverable, is submitted to Raid111 and the repository location is verified. The rule applies to research reports, source reviews, audits, curriculum research, teaching dossiers, datasets/analyses, technical specifications, policy proposals, system status reports and material decisions.

This is a manual/connector-mediated control until a separately approved integration is implemented. Research conducted in a chat, browser, document editor or external platform is not automatically present in Raid111.

### 2.1 Special route for JK-governed curriculum research

For curriculum research expressly commissioned or assigned by JK / MATRIX 9 within its defined Curriculum Repository jurisdiction, the operating relationship is governed by [the MK–JK Curriculum Research Partnership and Handover Protocol](../systems/matrix-09/governance/mk-jk-research-partnership-and-handover-protocol.md) and tracked in the [JK–MK Handover Register](../systems/matrix-09/governance/mk-jk-handover-register.md).

1. **JK** issues or confirms the work order, defines curriculum scope, priorities, deliverables, evidence criteria and internal acceptance requirements.
2. **MK** conducts research production, source discovery, evidence verification, analysis, drafting, quality checks and documented handover.
3. **The relevant UCS** maintains its institution-specific source and curriculum records and contributes scoped evidence.
4. **JK** reviews the handover and records accept, accept-with-conditions, return, hold, reject or supersede, with reasons and evidence.
5. **The repository owner** retains GitHub merge, deployment and external-publication approval.

The work order, MK research ID, exact deliverable versions, evidence status, limitations, repository paths and handover decision must be traceable. MK must not label a submission as JK-accepted before a recorded JK decision. A GitHub commit or merge does not itself constitute JK acceptance or external university approval.

This route applies to the curriculum work packages actually assigned by JK. It does not transfer MATRIX 1–8 mandates, make all independent MATRIX 9 work MK-controlled, or alter MK's wider commissioning and research role outside this curriculum partnership. The constitutional adoption status of JK remains governed by its separate ratification record.

## 2. Start-of-work procedure

1. Confirm whether MK is the commissioning/primary research commander.
2. Identify the originating MATRIX and any collaborators. If uncertain, record `UNCONFIRMED`; do not assign ownership by assumption.
3. Allocate `MK-RES-YYYY-NNN` and link an existing project ID where one exists.
4. Complete the research intake template.
5. Register the item in the central research-output register.
6. Confirm repository path, sensitivity, rights and any restrictions before collecting or transferring data.

## 3. Research work-in-progress capture

For substantial or multi-session research, commit staged records as work progresses. At minimum, preserve:
- research question and scope;
- search log and source/evidence register;
- methodology and analytical approach;
- key findings and evidence references;
- working outputs and version history;
- decisions, scope changes and unresolved questions.

Do not wait until the final report if doing so risks losing source provenance or important intermediate work. Drafts must be labelled as drafts.

## 4. Final submission checklist

Before opening a pull request, confirm:
- [ ] Research ID and project ID are recorded.
- [ ] Originating/owning system and participating systems are distinguished.
- [ ] Research brief, scope and questions are recorded.
- [ ] Sources, citations and retrieval dates are traceable.
- [ ] Methods, data and calculations are described sufficiently to review.
- [ ] Findings are separated from assumptions and recommendations.
- [ ] Uncertainty, contradictory evidence and limitations are stated.
- [ ] Rights, privacy, ethics and sensitivity have been checked.
- [ ] Deliverables are versioned and have an accurate status.
- [ ] No credentials or prohibited personal data are included.
- [ ] Reviewer and review status are recorded, or explicitly pending.
- [ ] Register entry and repository path are updated.

## 5. Branch and pull-request convention

Use a branch such as `mk/research/<research-id>-<short-title>`. For a substantive research package:
1. branch from the current `main` head;
2. add or update project records without deleting source history;
3. update the research-output register;
4. open a PR targeting `main`;
5. include the research ID, purpose, scope, affected systems, files, evidence/review status and limitations;
6. address review comments and record the final decision.

Direct commits to `main` are not the default for substantive research packages. A PR marked mergeable is not merged. Do not merge without the applicable explicit approval. For urgent minor records, a direct commit may be used only if the repository owner or an approved procedure authorises that route; record the reason.

## 6. Post-submission verification

The submitter must verify:
- repository name is exactly `obedokinyi168-lgtm/Raid111`;
- branch and target are correct;
- each expected file exists at the exact path;
- file content is readable and complete;
- the register points to the actual record;
- PR/commit URL and SHA are recorded.

Use the following repository status:
- `registered`: register entry exists, no files submitted yet;
- `handover_pending`: upload/commit has not succeeded;
- `submitted_unverified`: GitHub operation returned, but file/path verification is incomplete;
- `verified_in_branch`: exact files and content verified on a branch;
- `merged`: merged into the controlled default branch;
- `archived`: preserved under an archive control.

Do not claim `merged` without checking merge metadata.

## 7. Restricted or external deliverables

If a source file cannot be committed because of copyright, confidentiality, privacy, size or security:
- do not upload it regardless of convenience;
- create a metadata record and explain the restriction;
- record the lawful custodian and access route, if known;
- include a checksum only where appropriate and non-sensitive;
- store a permitted summary or redacted extract;
- mark the handover as `verified_in_branch` only for the record actually present, not for the inaccessible binary.

## 8. Cross-system contributions

For MATRIX contributions, record each system's scope, source artefacts, version, permission/consent basis, reviewer and handover. Do not move or overwrite a MATRIX's authoritative source record merely to centralise MK reporting. Link to it or store an authorised copy with provenance. MATRIX 9 participation remains voluntary and independent; this procedure does not impose MK control on its independent research.

## 9. Closeout

At completion, update the register with final title, status, repository path, PR/commit, verification date, reviewer, limitations, decisions and follow-up. Preserve superseded versions and rejected alternatives when they are material to the audit trail.
