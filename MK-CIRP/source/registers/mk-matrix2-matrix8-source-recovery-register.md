# MATRIX 2 / MATRIX 8 / CODE 4 / CONTENT — Source Recovery Register

**Register ID:** MK-REC-REG-M2-M8-001  
**Version:** 0.1.0-draft  
**Evidence cut-off:** 14 December 2026  
**Status:** Recovery tracking only; no authority or allocation change

| ID | Required source / evidence | Current repository evidence | Status | Required action |
|---|---|---|---|---|
| SRC-M2-01 | Complete CONTENT V2 master instrument | `systems/matrix-2/README.md` summarises mandate and workflows; full V2 not located | Not recovered | Locate original file/export; preserve unchanged and record provenance, version and completeness |
| SRC-M2-02 | CONTENT V2 approval/adoption record | Audit references approved workflow scope; no complete primary decision located | Not authenticated | Recover decision, approving body/person, competence, date and exact approved version |
| SRC-M2-03 | CONTENT exact 15-division schedule | 14 Dec audit identifies it as a recovery task; exact schedule not found in reviewed files | Not recovered | Obtain complete original schedule; authenticate every division title and mandate; no reconstruction |
| SRC-M2-04 | CONTENT V2 change/version history | README refers to framework approval and approved global scope; master history absent | Partial | Recover version log and amendments; map changes to approval evidence |
| SRC-M2-05 | CONTENT source directory and workflow specifications | `systems/CONTENT/README.md` and `systems/matrix-2/README.md` record eight workflows and directory layout | Partial | Inventory workflow source files, automation code, tests and handover records |
| SRC-C4-01 | CODE 4 founding charter | `systems/CODE-004/README.md` is a profile only | Not recovered | Locate original founding instrument and approval evidence |
| SRC-C4-02 | CODE 4 Version 1.1 architecture | `systems/CODE-004/verified-baseline.md` says V1.1 adopted | Summary only | Recover adopted full architecture and decision record |
| SRC-C4-03 | CODE 4 Version 1.2 methodology | `verified-baseline.md` says draft pending formal adoption | Draft status recorded; source incomplete | Recover full draft and any later approval/rejection decision; do not call adopted without evidence |
| SRC-C4-04 | CODE 4 exact 12-division register | Count of 12 recorded in `verified-baseline.md`; exact schedule absent | Summary only | Recover exact division schedule and originating approval |
| SRC-C4-05 | CODE 4 nine geographical research areas | Count of nine recorded in `verified-baseline.md`; exact schedule absent | Summary only | Recover exact area list and its status/approval |
| SRC-C4-06 | CODE 4 matrix allocation decision | `systems/CODE-004/README.md` and baseline say MATRIX 7; allocation register says MATRIX 2 | Conflict | Recover original allocation decisions and change history; document why the grouping differs |
| SRC-M8-01 | Complete ratified MATRIX 8 Constitution V1.0 | Repository ratification record and README summaries available | Summary/transcription only | Obtain authenticated complete source and verify text/version/hash |
| SRC-M8-02 | MATRIX 8 five schedules | Ratification record says five schedules; complete set not located in inspected files | Not recovered | Obtain all schedules; inventory names, page counts and integrity |
| SRC-M8-03 | MATRIX 8 Schedule I — 20 divisions | 20-division count recorded; exact titles not present in reviewed files | Not recovered | Import exact division titles and mandates from authenticated Schedule I |
| SRC-M8-04 | MATRIX 8 six governance-office titles | Count recorded in summaries; exact titles not present in reviewed files | Not recovered | Obtain exact titles and relevant constitutional provisions |
| SRC-M8-05 | M8-RAT-001 original ratification evidence | Repository ratification record identifies date and decision | Repository record available; original evidence not authenticated here | Recover signed/approved original decision and verify it matches repository record |
| SRC-M8-06 | MATRIX 8 register catalogue | `systems/matrix-08/registers/register-catalogue.md` lists M8-R01–M8-R15 | Repository transcription present | Verify against the ratified Constitution/schedules; do not change register identities |
| SRC-M8-07 | MATRIX 8 implementation evidence | `implementation/implementation-status.md` lists outstanding workstreams | Status register present | Preserve separate evidence for appointments, deployment, tests, backups and acceptance |
| SRC-MIX-01 | Provenance of `systems/matrix-02/` | Global University / CODE 4 README | Conflict unresolved | Recover creation/commit history and original system allocation |
| SRC-MIX-02 | Provenance of `systems/matrix-2/` | CONTENT README | Conflict unresolved | Recover creation/commit history and original system allocation |
| SRC-MIX-03 | Provenance of `systems/CONTENT/` | CONTENT workspace README | Partial | Inventory complete directory tree and associated source files |
| SRC-MIX-04 | Prior MATRIX 2 / MATRIX 8 allocation decisions | Allocation register V1.2; reconciliation plan; decision MK-GOV-DEC-2026-12-13-01 | Conflicting records; proposal preserved | Reconstruct dated sequence without retrospective rewriting |
| SRC-MIX-05 | Full affected-path/dependency inventory | Existing repository indexes and project records | Not complete | Search all paths, identifiers, team pairings, links, project references and automation configs after source recovery |

## Evidence status definitions

- **Not recovered:** no source located in the inspected repository scope.
- **Summary only:** a secondary profile or report describes the source but the complete primary instrument is absent.
- **Partial:** some framework or workflow material is present, but the source set is incomplete.
- **Conflict unresolved:** two or more repository records state incompatible identity, allocation or status.
- **Authenticated:** original source, version, completeness, origin and approval evidence have been independently checked and recorded. Do not assign this status based only on a filename or repository commit.

## Recovery controls

1. Preserve originals unchanged; store recovered copies in a controlled evidence directory only after provenance and permissions are checked.
2. Record exact source title, issuer/author, approval authority, version, date, page count, file type, custody source and SHA-256 hash where technically available.
3. Record missing pages, incomplete exports, OCR errors and unreadable sections.
4. Separate an original instrument from a repository transcription, summary, draft, proposal or later amendment.
5. Do not infer approval from a statement that a framework was “approved” unless the approving authority and decision evidence are available.
6. Do not equate the CONTENT 15-division claim with CODE 4's 12-division summary or MATRIX 8's 20-division constitutional architecture.
7. Do not change MATRIX 8's ratified identity, constitution, schedules, registers or allocation based on incomplete evidence.
8. Update this register append-only with source locators and review history.
