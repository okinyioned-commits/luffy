# MK Non-Constitutional Migration Inventory

**Source:** `obedokinyi168-lgtm/Raid111@main`  
**Destination:** `okinyioned-commits/luffy/MK-CIRP/`  
**Migration branch:** `mk-cirp/nonconstitutional-migration`  
**Status:** IN PROGRESS — DO NOT MARK COMPLETE

## Corrected scope

A complete RAID111 Git tree scan found 137 files whose paths contain MK/CIRP identifiers. After selecting MK system, MK-CIRP, MK governance, implementation, audit, operations, register, schema and build-tool paths (excluding unrelated project files that merely mention MK), 117 relevant files were identified: **111 provisionally eligible non-constitutional files and 6 excluded constitutional/constitutionally sensitive files**.

The eligible set includes the core MK-CIRP docs and related non-constitutional MK governance/implementation records. Some records that refer to MATRIX 9 or JK are retained as historical MK decision/reconciliation records; this does not extend MK-CIRP mandatory audit jurisdiction to JK.

## Destination verification

As of this inventory revision, **24 of 111 eligible source files** have exact matching Git blob SHAs somewhere in the Luffy migration branch. This is content-addressed verification of those 24 items. **87 eligible files remain pending transfer or destination verification.**

The 24 verified source/destination matches are:
- `MK-SYSTEM.md`
- `audit/MK-CIRP/AUDIT-PLAN-TEMPLATE.md`
- `audit/MK-CIRP/FINDING-AND-CORRECTIVE-ACTION-TEMPLATE.md`
- `audit/MK-CIRP/README.md`
- `audit/MK-FULL-SYSTEM-SCREENING-AND-RECTIFICATION-REPORT-2026-12-17.md`
- `docs/MK/APPOINTMENT_AND_DELEGATION_REGISTERS_V1.0_APPROVED_TEMPLATES.md`
- `docs/MK/APPOINTMENT_AND_DELEGATION_REGISTERS_V1.0_TEMPLATES.md`
- `docs/MK/CENTRAL_EXECUTIVE_SECRETARIAT_PROCEDURES_V1.0_DRAFT.md`
- `docs/MK/CENTRAL_GOVERNANCE_AND_ORGANIZATIONAL_STRUCTURE_V1.0_DRAFT.md`
- `docs/MK/MK_CIRP_AUDIT_MANUAL_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_AUDIT_UNIVERSE_REGISTER_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_CONTROLLED_AUDIT_REGISTERS_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_DECISION_MK-CIRP-DEC-001.md`
- `docs/MK/MK_CIRP_DECISION_MK-CIRP-DEC-002.md`
- `docs/MK/MK_CIRP_DIVISION_MANDATES_V1.0_CONSOLIDATED_APPROVAL_DRAFT.md`
- `docs/MK/MK_CIRP_DIVISION_MANDATES_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_ESTABLISHMENT_BLUEPRINT_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_ESTABLISHMENT_READINESS_GATE_REGISTER_V1.0.md`
- `docs/MK/MK_CIRP_ESTABLISHMENT_RESOLUTION_V1.0_SUBMISSION_DRAFT.md`
- `docs/MK/MK_CIRP_FRAMEWORK_REVIEW_REPORT_V1.0_REVISION_1.md`
- `docs/MK/MK_CIRP_FRAMEWORK_V1.0_REVISION_1_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_IMPLEMENTATION_ROADMAP_V1.0.md`
- `docs/MK/MK_CIRP_OPERATIONAL_AUDIT_TEMPLATES_V1.0_REVIEW_DRAFT.md`
- `docs/MK/MK_CIRP_REGISTER_DATA_DICTIONARY_V1.0_REVIEW_DRAFT.md`

## Excluded instruments (6)

The following source items are excluded from the Luffy migration under the user's instruction:
- `audit/MK-CIRP/MK-CIRP-CHARTER-DRAFT.md` — constitutionally sensitive charter draft.
- `docs/MK/CONSTITUTION_V1.0_RATIFIED.md` — MK Constitution.
- `docs/MK/INDEPENDENT_COMPLIANCE_AND_AUDIT_CHARTER_V1.0_DRAFT.md` — constitutional charter draft.
- `docs/MK/INDEPENDENT_COMPLIANCE_AND_AUDIT_CHARTER_V1.0_RATIFIED.md` — ratified constitutional charter.
- `governance/proposals/MK-CONSTITUTION-CLOSED-PORTFOLIO-AMENDMENT-PROPOSAL-V1.1.md` — constitutional amendment proposal.
- `governance/reconciliation/RAID111-MK-CONSTITUTIONAL-AUTHORITY-RECONCILIATION-V1.0.md` — constitutional authority reconciliation.

The MK-CIRP charter draft was already present in an earlier Luffy working copy before this corrected exclusion pass. It is not accepted as part of the canonical non-constitutional migration package and must remain excluded/quarantined from the active package.

## Verification controls

- Preserve RAID111 source files and commit history; no deletion or rewrite.
- Preserve source paths, source revisions and blob SHAs.
- Do not copy constitutional instruments into the canonical Luffy package.
- Preserve each document's actual draft, review, approved or ratified status; repository migration does not change approval status.
- Mark an item migrated only after its exact content is present in Luffy and destination SHA is recorded.
- Luffy is canonical for an item only after its item-level verification.
- Any uncertain constitutional classification remains excluded pending a separate review.

**Completion gate:** 111 eligible items must be reconciled; 6 exclusions must remain outside the canonical package; all destination content and provenance must be verified; then the migration PR may be reviewed for merge. Until then, migration status remains IN PROGRESS.
