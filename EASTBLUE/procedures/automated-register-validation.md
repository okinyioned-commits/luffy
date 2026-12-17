# EASTBLUE — Automated Register Validation Procedure

**Procedure ID:** EB-PROC-VALIDATE-001  
**Version:** 0.1.0-draft  
**Status:** Static validation control; operational acceptance pending

## 1. Purpose

The repository workflow `.github/workflows/eastblue-register-validation.yml` runs a deterministic Python validator against EASTBLUE's documentary registers on relevant pull requests and pushes to `main`. It is intended to catch missing register files, broken portfolio identifiers, loss of explicit terminated status for CODE-003, incomplete MATRIX 8 workstream coverage, duplicate/missing corrective-action IDs, and accidental removal of governance safeguards.

## 2. What it validates

- Presence of the required EASTBLUE baseline and companion registers.
- Presence of CODE-001 through CODE-008 in the status and inventory registers.
- Continued explicit TERMINATED / READ-ONLY classification for CODE-003.
- No MATRIX 8 representation as an invented CODE-009.
- Presence of the 15 MATRIX 8 assurance workstream identifiers.
- Uniqueness and completeness of the initial EB-ACT-001 through EB-ACT-015 action IDs.
- Project register's distinction between repository presence, verified output, acceptance and operational contribution.
- README index entries for the companion registers.
- Continued availability of the SOA-CODE-REV-001 governance safeguard.

## 3. What it does not validate

This is a static text and structure check only. It does not:
- execute or import any MATRIX code;
- contact a live service or health endpoint;
- verify runtime status, deployed versions or service availability;
- test whether a code fulfils its duties;
- establish that a project output is factually correct or accepted;
- authenticate a constitution, appointment, delegation or external approval;
- grant access, alter production data, deploy code or change permissions.

A passing workflow means only that the checked documentary invariants passed at the commit being tested. It is not an EASTBLUE operational certificate or a code ACTIVE — VERIFIED determination.

## 4. Change control and exceptions

Changes to the validator must be reviewed with the same care as changes to the registers it protects. Any changed expected identifier, lifecycle rule or governance safeguard must cite its source authority in the pull request. Do not weaken a check merely to make a workflow pass. If a source-system authority changes a valid system status, update the canonical record and validator together through reviewed change control.

The workflow uses read-only repository permissions and does not require secrets or production credentials.

## 5. Acceptance

The workflow is proposed as a non-destructive repository control. Its first successful GitHub Actions run, subsequent maintainability review and competent EASTBLUE acceptance are required before it is described as an operationally accepted control.
