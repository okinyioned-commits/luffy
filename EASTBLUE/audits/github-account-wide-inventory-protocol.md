# GitHub Account-Wide Inventory Audit Protocol

**Protocol ID:** EB-AUD-GH-001  
**Version:** 1.0.0  
**Applies to:** Portfolio inventory coordinated through Luffy  
**Authority boundary:** East Blue governs Luffy-local coordination and admission; source repositories retain their independent authority.

## 1. Audit objective

Establish a traceable, repeatable inventory of repositories visible to specifically connected GitHub identities; inspect their contents and histories; identify systems and canonical sources; and compare proposed Luffy copies without changing source repositories.

## 2. Audit phases and exit criteria

| Phase | Required work | Evidence required | Exit condition |
|---|---|---|---|
| A — Account enumeration | List repositories for each explicitly selected connected identity; paginate to exhaustion | Dated listing, account identity, page offsets, repository IDs/full names, visibility, default branch, archived state | Every returned page recorded; scope and access limitations stated |
| B — Repository metadata | Retrieve metadata for each repository | Repository ID, owner, permissions, default branch, visibility, archive state, URL | Metadata reconciled to register |
| C — Structural inventory | Inspect default-branch recursive tree and relevant branches/tags | Full tree, paths, object types, sizes, commit/tree identifiers; truncation status | Complete tree evidence or explicit limitation for every repository |
| D — Content and provenance | Inspect README, manifests, governance documents, source references, licenses and histories | File references, commit SHAs, authorship/history evidence, provenance statements | Classification supported by primary repository evidence |
| E — System classification | Identify candidate systems, modules, archives, placeholders and duplicates | Mandate, owner/custodian, constitution/version, source-of-record evidence | Unknowns retained as UNKNOWN; no name-based inference |
| F — Luffy comparison | Compare each relevant Luffy path against its proposed canonical source | Source and destination tree hashes/paths, missing/extra/changed files, commit mapping | Difference report reviewed; no claim of complete migration without reconciliation |
| G — Authority and admission | Obtain competent source-owner submission and conduct Luffy-local review | Explicit scope, owner authorization where required, rights, interface, security/privacy, test and rollback evidence | Separate recorded decision: APPROVE, CONDITIONAL, DEFER, REJECT or HOLD |
| H — Verification | Independently verify approved changes and operational claims | Reviewed PR, CI/test results, security review, deployment/runtime evidence, acceptance sign-off | Acceptance recorded only for the scope actually tested |

## 3. Required repository evidence fields

For every repository, record:
- account identity and repository full name/immutable repository ID;
- visibility, archive status, default branch, permissions and repository URL;
- tree/commit identifiers and whether the tree response was complete;
- branches, tags, releases, workflows and relevant commit history;
- key files and system classification;
- asserted owner, independently verified owner evidence, custodian and source-of-record status;
- constitution/mandate title, version, date and provenance where present;
- Luffy destination path, comparison result and migration decision;
- risks, access limitations, unresolved questions and reviewer.

## 4. Non-destructive controls

- Read-only inspection is the default.
- Do not write to source repositories during inventory.
- Do not infer authorization from account access, repository visibility, names, README claims or prior planning messages.
- Do not transfer constitutions, reserved powers, audit authority or ownership by copying files.
- Do not expose secrets. Record only the presence and remediation status of suspected secret material; never reproduce secret values.
- Do not change repository visibility, collaborators, branch protections, default branches or settings under this protocol.
- Keep evidence snapshots dated and immutable by commit/reference where practical.

## 5. Special governance boundaries

- Luffy's repository inventory and this portfolio register are distinct records.
- East Blue's authority is limited to Luffy-local governance and decisions within its established mandate.
- MJ, JK, CSC, MKCSP and other independent systems require their own provenance and authority verification before any admission proposal.
- MK-CIRP remains a draft documentary copy in Luffy unless separately and narrowly proposed for Luffy-local use. MK governance is not seeded in Luffy.
- RAID111 remains the MK-CIRP source of record unless competent source authority establishes otherwise.
- No system becomes operational merely because its files are present.

## 6. Audit result vocabulary

- **VERIFIED:** Direct evidence supports the specific claim.
- **PARTIALLY VERIFIED:** Some required evidence exists; gaps remain.
- **NOT FOUND IN INSPECTED SCOPE:** Search was completed within a defined scope and found no evidence.
- **UNKNOWN / NOT VERIFIED:** Evidence is insufficient or scope incomplete.
- **BLOCKED:** Access, truncation, permissions or another constraint prevents verification.
- **NOT APPLICABLE:** The requirement does not apply, with rationale recorded.

Never convert NOT FOUND IN INSPECTED SCOPE into a claim of global absence.

## 7. Required outputs

1. Account-wide repository register.
2. Per-repository metadata and structural inventory.
3. System/source-of-record and authority register.
4. Luffy-to-source comparison and migration gap report.
5. Admission decision log and approvals.
6. Independent verification and operational acceptance report.
7. Dated audit run log with reviewer, evidence references and unresolved limitations.

## 8. Completion standard

The account-wide inventory is complete only for the named connected identities and the fully enumerated pages. The broader repository audit is complete only when each in-scope repository has a recorded inspection result or explicit blocker. Migration, admission, integration and operational acceptance are separate decisions and must never be inferred from inventory completion.
