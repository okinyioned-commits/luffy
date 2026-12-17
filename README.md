# LUFFY — Unified Systems Repository

**Repository:** `okinyioned-commits/luffy`  
**Governance model:** East Blue-governed federated system architecture  
**Repository role:** Central integration, documentation, and system registry  
**Governance status:** Architecture directive recorded; ratification and implementation gates remain evidence-based.

## Authority hierarchy

- **EASTBLUE** is the Governor and Core System Authorizer for the Luffy system environment. It owns the system-wide governance framework, admission and integration criteria, core-system authorization register, cross-system standards, and release/acceptance gates.
- **LUFFY** is the central host and integration repository. It maintains the canonical system catalogue, shared interfaces, integration records, documentation, and implementation evidence. Luffy does not independently override East Blue authorization decisions.
- **Constituent systems** retain their identities, specialist functions, internal records, and originating authority. They must obtain East Blue authorization before being designated a Luffy core system or integrated into shared core services.
- **MK-CIRP** remains a distinct system package. Its copied documents remain in their original draft/approval states; inclusion in Luffy is not ratification.

## Operating rules

1. No system becomes a Luffy core system without a recorded East Blue authorization decision.
2. No integration, shared interface, production release, or cross-system change bypasses its applicable East Blue gate.
3. Each system's constitution, source ownership, reserved powers, and internal approval route remain intact unless its competent authority expressly changes them.
4. East Blue authorization does not itself grant GitHub permissions, credentials, data access, or deployment rights.
5. Preserve source provenance, commit history, versioning, audit evidence, and rollback paths.
6. Mark proposals, drafts, approvals, implementation, tests, and operational acceptance as distinct states.
7. If an East Blue decision conflicts with a constituent system's binding constitution or reserved authority, pause the affected action and resolve the conflict through the competent authorities; do not silently override either instrument.

## System directory

- `EASTBLUE/` — governor, authorization framework, assurance, and oversight.
- `MJ/` — system package.
- `MK-CIRP/` — copied MK-CIRP documents; approval states preserved.

The directory is an evolving catalogue, not proof that every source repository or system has been migrated. See `EASTBLUE/governance/core-system-authorization-charter.md` and the East Blue authorization register.
