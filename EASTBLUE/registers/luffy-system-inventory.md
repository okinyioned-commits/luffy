# Luffy System Inventory — East Blue Only

**Register ID:** EB-REG-LUFFY-INV-001  
**Version:** 2.0.0  
**Authority:** East Blue — Luffy-local Governor, Master Coordinator, Supervisor and Core System Authorizer  
**Repository:** `okinyioned-commits/luffy`  
**Branch:** `main`  
**Evidence cut-off:** 17 December 2026  
**Current commit:** `398526fbd2eda669ee03656bd62d2bdc98eee696`  
**Status:** East Blue is the sole retained system package in Luffy.

## 1. Sole retained system

| System | Path | Status | Authority |
|---|---|---|---|
| EASTBLUE | `EASTBLUE/` | Sole system retained in Luffy. Governance, registers, audits, procedures, roadmap and verification materials retained. | East Blue has Luffy-local authority only. |

## 2. Retained East Blue support

| Path | Purpose |
|---|---|
| `.github/workflows/eastblue-governance.yml` | Root GitHub Actions workflow for East Blue validation |
| `scripts/validate_eastblue_registers.py` | Root register-validation script |
| `EASTBLUE-support/` | East Blue validation support materials |
| `LICENSE` | Repository-level licence |

## 3. Removed from the Luffy working tree

The following non-East-Blue packages and root descriptive file were removed from the current `main` tree in commit `398526fbd2eda669ee03656bd62d2bdc98eee696`:

- `JK/`
- `MJ/`
- `MK-CIRP/`
- `bot-program/`
- `Curriculum-work-space-/`
- Root `README.md`

This was a Luffy repository cleanup only. No canonical source repository was modified. The external systems' constitutions, owners, source repositories and records remain outside this change.

Historical East Blue audit records may refer to previously inspected external systems. They are retained as East Blue audit history, not as admitted or active Luffy systems.

## 4. Current tree verification

The recursive Git tree after cleanup contains 62 entries and is not truncated. It contains only:
- `EASTBLUE/`
- East Blue workflow/support paths under `.github/`, `EASTBLUE-support/` and `scripts/`
- Root `LICENSE`

No other system package remains in the current tree.

## 5. Authority and admission rule

East Blue is the only system currently retained in Luffy. Any future proposal to add another system requires:
1. verified system identity and canonical source;
2. competent source-owner authorization where required;
3. complete provenance and rights review;
4. security and architecture assessment;
5. a written East Blue Luffy-local admission decision;
6. a separate implementation and operational acceptance decision.

No external authority is assumed or transferred by this inventory.
