# MK SYSTEM — Jotform-to-GitHub Evidence Handover Procedure

**Procedure ID:** MK-OPS-JF-001  
**Version:** 0.1.0-draft  
**Control date:** 14 December 2026  
**Status:** PROPOSED MANUAL PROCEDURE — NOT AUTOMATED

## 1. Objective

Define a safe, traceable way to transfer validated, non-sensitive conclusions from Jotform reporting submissions into MK's GitHub governance repository without transferring raw personal or restricted data or bypassing source-system authority.

## 2. Trigger and scope

The procedure begins when an authorised reviewer receives a Jotform submission concerning MATRIX 1–9. It covers evidence triage, validation, Sign record use where appropriate, and preparation of a proposed GitHub change.

This is a manual handover. No webhook, direct connector, scheduled job or automatic GitHub write is currently configured or verified.

## 3. Intake controls

For each submission, record:
- Jotform form ID and submission ID;
- received timestamp and reporting period;
- declared MATRIX and exact system name;
- submitter's stated name and role, with appointment status separately verified or unverified;
- source-system validation state;
- evidence references and confidentiality classification;
- review owner and review date.

Do not equate form completion with validation. Treat unsupported claims as reported, not verified.

## 4. Evidence triage

The reviewer checks:
1. Is the submitter's scope and identity sufficiently established for the requested action?
2. Is the source instrument identified by exact title, version and date?
3. Do references resolve to the source evidence or a controlled custodian?
4. Does the claim match the current allocation register and relevant source-system record?
5. Are dates, versions and status labels consistent?
6. Is any restricted or sensitive information present?
7. Does the proposed action affect a MATRIX's mandate, constitution, divisions, personnel, permissions, finances, data access or reserved decisions?

If a matter is reserved, disputed or unsupported, stop the substantive change and refer it to the competent originating authority. Keep its status as not verified, pending or deferred as applicable.

## 5. Jotform Sign use

Use the Sign attestation/review record only when a signature adds evidentiary value to a clearly scoped attestation. Before sending:
- identify each proposed signer;
- verify the signer's actual role and the source instrument for that role;
- confirm the content, signer order and permitted purpose;
- obtain explicit approval to send.

The current Sign template has three unassigned signer roles. No one is appointed or authorised by the template. Do not enter guessed names or email addresses and do not send the existing draft without the required approvals.

## 6. GitHub preparation

1. Select the appropriate private repository and verify its current default branch.
2. Create a separate feature branch from the inspected base commit.
3. Add only the minimum non-sensitive evidence summary, source references, dates, reviewer findings and proposed record changes.
4. Do not upload raw Jotform response exports, personal details, credentials, restricted institutional documents or private attachments.
5. Open a pull request describing the purpose, evidence, affected records, unresolved questions, safeguards and acceptance criteria.
6. Keep the pull request unmerged until explicit user approval and all required originating-MATRIX approvals have been evidenced.
7. On approval, merge through the normal repository review process and record the resulting commit/PR reference in the relevant register.

A GitHub merge is a repository change only. It does not by itself ratify a constitution, appoint an officer, grant delegation, approve cross-system access or establish operational acceptance.

## 7. Error and exception handling

- **Missing evidence:** request the exact source instrument or controlled evidence reference; do not reconstruct it.
- **Contradictory records:** preserve both sources and open a reconciliation action.
- **Sensitive information:** stop transfer, restrict access and use a non-sensitive reference.
- **Unverified authority:** do not send for signature in an official capacity or treat the response as binding.
- **Duplicate submission:** record the duplicate relationship and avoid duplicate GitHub changes.
- **Failed or ambiguous transfer:** inspect existing state before retrying; do not assume a write failed.
- **Integration outage:** use the controlled manual process and record the outage; do not create an unreviewed fallback channel.

## 8. Minimum audit trail

Each handover record should link:
- source form ID and submission ID;
- reporting MATRIX and period;
- evidence register references;
- Sign document ID and status, if used;
- reviewer, review date and disposition;
- GitHub repository, branch, PR and commit;
- user and originating-system approvals where required;
- any restrictions, exceptions and follow-up actions.

## 9. Completion criteria

A handover is complete only when the evidence has been checked, the correct authority path has been followed, the proposed GitHub change has passed review and the resulting repository reference has been recorded. Until then, label it intake received, under review, evidence requested or proposed—not implemented or accepted.
