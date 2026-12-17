# GitHub Account-Wide Repository Register

**Register ID:** EB-REG-GH-ACC-001  
**Version:** 1.0.0  
**Register owner:** East Blue — Luffy-local portfolio coordination  
**Snapshot date:** 17 December 2026  
**Destination record:** `okinyioned-commits/luffy`  
**Status:** Initial two-account enumeration recorded; repository content audit pending.

## 1. Purpose and scope

This register extends the Luffy-only repository inventory with a portfolio-level snapshot of repositories returned by the connected GitHub integrations for the two explicitly selected accounts. It is an account-accessible repository enumeration, not a claim that every repository on GitHub or every repository belonging to the human account holder has been discovered.

The listing call returned 18 repositories for `obedokinyi168-lgtm` and 3 for `okinyioned-commits`. A second page request at offset 100 returned zero additional repositories for each account. Total recorded: **21 repositories**.

## 2. Repository register

| Repository | Account role | Visibility | Default branch | Archived | Enumeration result |
|---|---|---|---|---|---|
| obedokinyi168-lgtm/code2-unified-intelligence-workbench-and-set | Source | public | main | No | Listed |
| obedokinyi168-lgtm/bot-program | Source | private | main | No | Listed |
| obedokinyi168-lgtm/Raid111 | Source | private | main | No | Listed |
| obedokinyi168-lgtm/curriculum-matrix- | Source | private | main | No | Listed |
| obedokinyi168-lgtm/king | Source | private | main | No | Listed |
| obedokinyi168-lgtm/uon | Source | private | main | No | Listed |
| obedokinyi168-lgtm/cairo | Source | private | main | No | Listed |
| obedokinyi168-lgtm/Cambridge- | Source | private | main | No | Listed |
| obedokinyi168-lgtm/Oxford- | Source | private | main | No | Listed |
| obedokinyi168-lgtm/KU | Source | private | main | No | Listed |
| obedokinyi168-lgtm/-Natural-resource-management- | Source | private | main | No | Listed |
| obedokinyi168-lgtm/delh | Source | private | main | No | Listed |
| obedokinyi168-lgtm/havard | Source | private | main | No | Listed |
| obedokinyi168-lgtm/Heidelberg | Source | private | main | No | Listed |
| obedokinyi168-lgtm/Peking | Source | private | main | No | Listed |
| obedokinyi168-lgtm/mit | Source | private | main | No | Listed |
| obedokinyi168-lgtm/MJ | Source | private | main | No | Listed |
| obedokinyi168-lgtm/Curriculum-work-space- | Source | private | main | No | Listed |
| okinyioned-commits/Palmer | Destination | public | main | No | Listed |
| okinyioned-commits/central-inteligence- | Destination | private | main | No | Listed |
| okinyioned-commits/luffy | Destination | public | main | No | Listed |

## 3. Summary

| Account | Repositories returned | Public | Private |
|---|---:|---:|---:|
| `obedokinyi168-lgtm` | 18 | 1 | 17 |
| `okinyioned-commits` | 3 | 2 | 1 |
| **Total** | **21** | **3** | **18** |

All 21 listed repositories reported `main` as the default branch and were not marked archived in the returned listing.

## 4. Evidence boundaries

The listing verifies repository names, account association, visibility, default branch and archived status as returned by GitHub at the snapshot time. It does **not** yet verify:
- complete file trees, file contents, branches, tags, releases, commit histories or large-file objects;
- system identity, ownership, mandates, constitutions, custodians or source-of-record status;
- migration completeness, content equivalence, integration, runtime, deployment, security or operational acceptance;
- repositories not visible to the connected identities or repositories on other accounts/organizations.

A repository name is not proof that it contains a functioning system. A repository appearing in this register does not grant Luffy, East Blue or any other system authority over it.

## 5. Governance and handling rules

1. Treat source repositories as read-only during this inventory exercise.
2. Preserve each repository's independent authority, constitution, ownership, history and provenance.
3. Do not copy, move, merge, delete, rename, change visibility, alter permissions or modify branches as part of enumeration.
4. Record any proposed migration as a separate scoped proposal with source-owner authorization and a complete before/after tree comparison.
5. Keep MK-CIRP and RAID111 source-of-record boundaries intact; this register does not transfer MK governance into Luffy.
6. East Blue may coordinate Luffy-local review and admission; this register does not grant authority over external repositories.
7. Update this register after a new enumeration and retain dated snapshots rather than silently overwriting historical evidence.

## 6. Related records

- `EASTBLUE/registers/luffy-system-inventory.md` — Luffy repository's own component snapshot.
- `EASTBLUE/audits/github-account-wide-inventory-protocol.md` — audit procedure and evidence checklist.
- `EASTBLUE/audits/github-account-wide-inventory-run-2026-12-17.md` — this snapshot's execution record.

## 7. Review status

**Enumeration:** COMPLETE for the two connected account identities and the returned pages.  
**Repository content inspection:** NOT STARTED.  
**Cross-repository system classification:** PENDING.  
**Migration comparison:** PENDING.  
**Admission and operational acceptance:** NOT GRANTED by this register.
