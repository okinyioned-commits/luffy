# MK SYSTEM — Jotform, Jotform Sign and GitHub Integration Specification

**Document ID:** MK-INT-JF-001  
**Version:** 0.1.0-draft  
**Control date:** 14 December 2026  
**Status:** PILOT ASSETS CREATED; END-TO-END INTEGRATION NOT VERIFIED  
**Repository:** `obedokinyi168-lgtm/Raid111`  
**Review branch:** `mk/jotform-sign-github-integration-2026-12-14`

## 1. Purpose

Establish a controlled reporting and evidence workflow using:

- **Jotform:** structured intake of MATRIX 1–9 status and evidence submissions.
- **Jotform Sign:** a signable attestation and administrative review record.
- **GitHub:** version-controlled governance documentation, controlled evidence references, review history and proposed changes.

The intended result is a reliable intake-and-review process for MK's non-binding portfolio monitoring arrangements. It must preserve the independence, mandates, records and approval powers of every constituent MATRIX.

## 2. Current implementation boundary

This is an initial connector-assisted pilot. The reporting form and signable review record have been created and inspected. Documentation is being prepared on a separate GitHub branch.

**No direct API, webhook, scheduled synchronisation, bidirectional sync or automatic GitHub commit from Jotform has been configured or tested.** Until a later separately authorised and tested integration exists, the Jotform-to-GitHub handover is manual and review-gated.

No production infrastructure, database, Vercel deployment, Supabase project, GitHub default branch or repository visibility has been changed. No credentials, tokens or private keys are stored in this repository.

## 3. System boundaries

### Jotform intake
Collects reports submitted by users. A submission is source material, not proof that every assertion is true. The receiving reviewer must preserve the submission reference, reporting period, source-system validation state and evidence limitations.

### Jotform Sign
Provides a separate signable administrative record. A signature establishes only the signer's attestation within the stated scope. It does not independently prove appointment, delegation, constitutional authority, consent, ratification, project approval or operational acceptance.

### GitHub governance repository
Raid111 is the MK governance record location. Proposed changes are placed on a feature branch and submitted for review. Raw submissions, private personal data and restricted institutional material must not be copied into GitHub. Use non-sensitive evidence references and controlled custodial locations.

### BOT PROGRAM repository
The separate repository `obedokinyi168-lgtm/code2-unified-intelligence-workbench-and-set` remains the BOT PROGRAM software codebase. This integration pilot does not merge the BOT PROGRAM software repository with MK's governance repository and does not establish a live software connector between them.

## 4. Created assets

| Asset | Identifier | Verified state | Intended use |
|---|---|---|---|
| MK SYSTEM — MATRIX 1–9 Status & Evidence Submission | Jotform form `263475560969069` | ENABLED; 0 submissions at inspection | Intake channel |
| MK SYSTEM — MATRIX Status Submission Attestation and Review Record | Jotform Sign form `263475637091060`; document `263474773922063` | DRAFT; 3 signer roles with blank names/emails; 0 copies sent; 0 completed | Attestation and administrative review |
| MK SYSTEM — Proposed Authority and Delegation Instrument (Review and Adoption) | Existing Jotform asset `263474702658061` | Fetch reports form, ENABLED, 36 questions, 0 submissions | Existing separate authority-evidence questionnaire; not an adopted instrument |

The new intake form's share URL is:
https://form.jotform.com/263475560969069

The new Sign document's builder URL is:
https://www.jotform.com/sign/263475637091060

The new Sign document is a draft only. The three signer roles are unassigned. It has not been sent, no signer has viewed or signed it, and no approval is recorded. Do not send it until the actual signers and the basis of their authority are identified and approved.

## 5. Reporting content and controlled status vocabulary

The intake form records the reporting MATRIX, exact system name, period, submitter and stated role, governing instrument/version, current status, completed work, projects, milestones, evidence references, risks, dependencies, requested decisions, next-period priorities, confidentiality classification and source-system validation.

Use the existing MK portfolio vocabulary exactly:

- Not assessed
- Evidence requested
- Draft / proposed
- User-directed
- Approved
- Implemented
- Tested
- Verified
- Operationally accepted
- Deferred / blocked
- Not applicable

Every material status claim requires an as-of date and evidence reference. A submitted report must not upgrade a status unless the relevant evidence has been checked and, where required, validated by the originating MATRIX or competent authority.

## 6. Controlled operating sequence

1. The submitter selects the reporting MATRIX and completes the Jotform intake form.
2. The intake is recorded in Jotform. The submission ID and timestamp are retained.
3. A reviewer checks completeness, source references, privacy classification, status vocabulary, contradictions and evidence sufficiency.
4. The reviewer requests clarification where required. Unverified information remains labelled as reported or not verified.
5. Where appropriate, the submitter and administrative reviewer complete the Jotform Sign record. Signer roles must be assigned only to identified persons whose stated role and authority have been checked for the particular attestation.
6. The reviewer prepares a non-sensitive evidence summary and proposed register changes.
7. A GitHub feature branch is used for proposed governance-record changes. A pull request describes the evidence, affected files, review criteria and unresolved questions.
8. Review and approval follow the relevant MK and originating-MATRIX authority rules. A GitHub merge is not itself a constitutional decision or source-MATRIX approval.
9. Following authorised acceptance, the repository record is updated and the Jotform submission/Sign document references are cross-linked where appropriate.

## 7. Privacy and information handling

- Classify material before transfer.
- Do not upload credentials, tokens, passwords, identity documents, private phone numbers, health data or other sensitive personal information.
- Do not place restricted source records in GitHub. Record a non-sensitive reference and the authorised custodian instead.
- Do not publish a submission or distribute its contents merely because a form link exists.
- Limit access and sharing according to the actual account and repository permissions; do not assume that a URL alone provides suitable access control.
- Retain source provenance and do not silently rewrite disputed submissions.

## 8. Approval gates

Separate approval is required before:
- assigning real signers or entering their email addresses;
- sending a Sign document or form notification to external recipients;
- enabling automated workflows, webhooks or API synchronisation;
- copying submissions or attachments into GitHub;
- changing repository permissions or visibility;
- deploying or changing production infrastructure;
- merging this integration pull request;
- treating a report, review or signature as a reserved constitutional or institutional decision.

## 9. Acceptance tests for a future live integration

A future direct integration is not accepted until all of the following are demonstrated:

1. Authentication uses a least-privilege, revocable integration credential held outside source control.
2. A test submission is received with a stable Jotform submission identifier.
3. Duplicate delivery and retry behaviour are handled idempotently.
4. Only approved, non-sensitive fields are transferred.
5. A provenance record preserves form ID, submission ID, submitter-declared MATRIX, timestamps and transformation version.
6. The process creates a proposed GitHub change on a non-default branch, never an unreviewed default-branch write.
7. Human review and explicit approval are required before merge.
8. Sign status is checked from Jotform Sign's authoritative status result, not inferred from a generated PDF or email.
9. Access-control, error handling, audit logging and deletion/retention behaviour are tested.
10. A rollback and incident procedure is documented.

Until these tests pass, the status remains **manual handover pilot; direct synchronisation not implemented**.

## 10. Related governance records

- `MK-SYSTEM.md`
- `registers/mk-matrix-portfolio-monitoring-register.md`
- `governance/mk-portfolio-monitoring-procedure.md`
- `registers/mk-matrix-contact-representation-register.md`

The portfolio monitoring register and procedure remain proposed working instruments. This integration specification does not adopt them, amend any MATRIX mandate, appoint a Coordination Secretariat or confer new authority.
