# MK SYSTEM — MATRIX Identity and Code Standard

**Standard ID:** MK-GOV-STD-001  
**Version:** 1.1.0-draft  
**Prepared:** 14 December 2026  
**Status:** Proposed repository-wide metadata and naming standard; pending review and approval  
**Applies to:** MK SYSTEM documentation and project records in Raid111

> This standard records the current MK constituent directory as MATRIX 1–8. JK, formerly identified as MATRIX 9 in historical Raid111 records, is a separate independent external system and is not an MK constituent. The current directory is controlled by `registers/matrix-allocation-register.md`.

## 1. Governing principles

1. MK SYSTEM is the umbrella coordination identity; MATRIX 1–8 are the independent constituent systems of MK. JK is external and independent.
2. MATRIX number is the canonical current system identifier. Historical CODE labels are provenance aliases and must be preserved exactly.
3. A historical CODE must never be silently converted into a new MATRIX number, and a MATRIX number must not be inferred from a legacy label without the allocation register.
4. Every project must distinguish its coordinating umbrella, accountable/owning system, participating systems, historical identifiers, and approval state.
5. Collaboration does not transfer ownership, authority, source custody, or data permissions.
6. Unknown ownership, approval, code lineage, or effective dates must be marked `Pending verification`, not guessed.
7. Existing project IDs and paths are immutable identifiers unless a separately approved migration record maps old to new. Do not mass-rename existing projects.
8. Draft, proposed, user-directed, constitutionally adopted, approved, verified, implemented, deployed, tested, and operationally accepted are distinct states.
9. Directory allocation, constitutional ratification, implementation and operational acceptance are separate controls.

## 2. Current recorded MATRIX directory

The allocation register is the controlled directory source.

| Canonical ID | Current system identity | Historical identifier / provenance |
|---|---|---|
| `MATRIX_1` | Business, Economics, Finance and Digital Economy Research System | `CODE 6` |
| `MATRIX_2` | Global University Academic Investigation Program | `CODE 4` |
| `MATRIX_3` | Geographical Research System | `CODE 8` |
| `MATRIX_4` | Research Operations Framework | `CODE 7` |
| `MATRIX_5` | Technical Research System | `CODE 002`; historical alias `CODE 2` |
| `MATRIX_6` | Academic Research System | `CODE 001` |
| `MATRIX_7` | Theory Development, Knowledge Innovation and Discipline Formation System | `CODE 5` |
| `MATRIX_8` | Independent Global Knowledge, Research and Institutional Development System | Former `CONTENT` programme; historical provenance only |
| `MATRIX_9` | Curriculum Development and Educational Systems Research Matrix | No historical CODE assigned |

MATRIX 8's current constitutional identity is governed by Constitution V1.0 and ratification decision M8-RAT-001 dated 12 December 2026. Former CONTENT is historical provenance only.

JK (formerly MATRIX 9) is an independent external system under its own owner-ratified Version 2.0 Constitution, effective 17 December 2026. Its canonical repository is `obedokinyi168-lgtm/curriculum-matrix-`. The former MATRIX 9 allocation in Raid111 is historical only and does not make JK an MK constituent.

## 3. Other identities and exclusions

- **MK SYSTEM:** umbrella identity; use `MK` or `MK_SYSTEM` in metadata, never as a MATRIX number.
- **OBEJOSEMATRIX:** independent research-investigation, intelligence and archival service system; outside MATRIX 1–8, not a tenth MATRIX, and not absorbed into JK or any other MK constituent.
- **CODE 3:** terminated historical system. Preserve its records read-only; do not reactivate or reassign its identifier.
- **CONTENT:** retain as a legacy programme designation and provenance label where source records use it. It is not a new current MATRIX code.

## 4. Canonical metadata fields

Every project README and substantive project record should record, where known:

| Field | Required meaning | Example |
|---|---|---|
| `umbrella_id` | Umbrella coordination identity | `MK_SYSTEM` |
| `project_id` | Stable project identifier | `M3-AGG-UG-001` |
| `project_title` | Human-readable title | `Agricultural Geography` |
| `owning_matrix_id` | One accountable MATRIX, or `UNCONFIRMED` | `MATRIX_3` |
| `historical_system_code` | Exact historical code for owning system, or none assigned | `CODE 8` |
| `participating_matrix_ids` | Explicit collaborators; no implied authority | `MATRIX_8` |
| `project_status` | Draft / proposed / approved / implemented / accepted | `draft` |
| `approval_status` | Approval state and approving authority | `pending` |
| `verification_status` | Evidence verification state | `partially_verified` |
| `source_lineage` | Original path, record, or source reference | repository-relative path |
| `last_reviewed` | ISO date of last substantive review | `2026-12-14` |

Use the existing common record metadata schema in `schemas/record-metadata.md`. Additional fields are additive and must not break existing records or reinterpret `owning_system_id`.

## 5. Project identifier format

For new projects only, the recommended format is:

`M{matrix-number}-{DOMAIN}-{LEVEL}-{NNN}`

Examples:
- `M3-AGG-UG-001` — MATRIX 3, Agricultural Geography, undergraduate, sequence 001.
- `MII-UG-MK-01` — existing identifier; preserve as recorded.
- `PGII-SEKU-MK-001` — existing identifier; preserve as recorded.

The format is a recommendation for future identifiers, not a mandate to rename current project IDs. Register each new ID before creating its project directory. IDs must be unique within the repository.

## 6. Repository path conventions

Recommended locations:

- `projects/<project-slug>/README.md` for cross-system or umbrella-coordinated projects.
- `systems/matrix-XX/projects/<project-slug>/README.md` when a project is primarily owned by that MATRIX.
- `governance/decisions/` for formal allocation or governance decisions.
- `registers/` for authoritative cross-repository indexes.
- `archive/` for superseded or terminated material retained under read-only controls.

Do not relocate existing project directories solely to make the layout uniform. If a move is necessary, record old path, new path, reason, decision, date, and all updated references.

## 7. Allocation conflict and change control

A proposed change to any system's name, MATRIX number, historical-code mapping, ownership, or constitutional identity requires:
1. authenticated originating instruments and source lineage;
2. confirmation of the competent approval authority;
3. review against affected constitutions and ratification records;
4. dependency inventory across directories, projects, registers, workflows, PRs, and external references;
5. explicit approval of exact before/after wording;
6. a versioned decision and allocation-register amendment;
7. independent review and post-change verification.

Until those gates are satisfied, label the matter `proposal_pending`; do not update canonical assignments, rewrite historical records, or propagate a proposed code. This process does not prevent recording the user's explicit direction as a new directory allocation while separately marking constitutional ratification pending.

## 8. Validation checklist

- [ ] MATRIX number and system name match the current allocation register.
- [ ] Historical identifier is copied exactly from a controlled source, or explicitly marked none assigned.
- [ ] Project ID is unique and existing IDs have not been silently renamed.
- [ ] Accountable owner is explicit or marked unconfirmed.
- [ ] Collaborators are listed separately from the owner.
- [ ] Project status, approval status, and verification status are not conflated.
- [ ] Sources, versions, dates, and unresolved issues are recorded.
- [ ] No credentials or unnecessary sensitive personal data are committed.
- [ ] Cross-system access and handovers are explicitly authorised.
- [ ] Constitutional ratification and operational acceptance have evidence.

## 9. Authority and maintenance

This is a proposed repository metadata standard. It does not override MK SYSTEM's charter, the allocation register, any MATRIX constitution, or an authorised governance decision. The register owner must approve the standard before it is treated as binding. Review this document when the allocation register or repository metadata schema is formally amended.
