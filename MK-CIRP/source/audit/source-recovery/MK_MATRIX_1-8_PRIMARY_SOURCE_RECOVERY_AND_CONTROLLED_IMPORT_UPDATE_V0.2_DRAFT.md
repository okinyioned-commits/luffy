# MATRIX 1–8 — Primary-Source Recovery and Controlled Import Update

**Record:** MK-PSR-CI-2026-12-19-002  
**Version:** 0.2.0-draft  
**Branch:** `mk/matrix-1-8-parallel-execution-evidence-reconciliation`  
**Scope:** MATRIX 1–8  
**Purpose:** Record newly recovered Library evidence, verify what it establishes, and control import into Raid111 without treating a catalogue record as constitutional approval.

## 1. Evidence rules

- A Library search hit establishes that a file record is discoverable, not that its contents are authentic, approved, adopted or operational.
- Full-file inspection, version identity, integrity digest, origin/owner, approval instrument and custody are separate checks.
- Repository copies are controlled evidence copies; they do not become the originating instrument.
- No missing charter, schedule, signature or approval is reconstructed.
- Where an exact original binary was not imported, this report records a metadata/provenance catalogue entry only. The source remains in the Library pending binary transfer and checksum verification.

## 2. Newly inspected primary or near-primary source material

### CODE 001 — MATRIX 6
**Recovered and inspected:** `Code_001_Implementation_Execution_Release_0_5_M007_2026-12-09.xlsx`, Library file ID `file_0000000040e88211bae4e709c984b642`, Library record `libfile_8c13178d9fa48191b4eeb62db7695010`. SHA-256 of the materialized bytes: `9df3acd6983b6c19ecf1196f2afb2fdf35814d760d6beae3b1033145b2b0618c`.
- Workbook inspected across its 47 tabs, including source register, extraction register, evidence claims, role matrix, pilot register, audit findings and change log.
- It records CODE 001 V1–V5 as Sections 1–47 and V6 as Sections 48–52. It reports maturity M1 (specified), not operationally accepted. The named role matrix leaves assignees unassigned. Pilot acceptance and independent reviewer sign-off remain open.
- A later indexed content workbook, `Code_001_Execution_Release_0_11_Amendment_Control_Update_2026-12-11.xlsx`, is also discoverable. It is a later amendment-control/content index, not proof of final constitutional adoption or completed operations.
- **Determination:** substantial framework and implementation-control evidence recovered; no final ratification/operational acceptance inferred. Controlled source metadata is recorded here; original binary has not yet been committed to Raid111.

### CODE 2 — MATRIX 5
**Recovered and inspected:** `Code_2_Version_7_Developed_Using_Code_001.docx`, Library record `libfile_fa5de7d64f9881919cc1792339ff7331`. SHA-256 of materialized bytes: `ab9dd68a2fb067a9643d917dd06e2866925875a180cd1c19fed77e7fa4fda2cd`.
**Recovered and inspected:** `Code_2_Master_Version_Archive_Register_v1_4-1.xlsx`, Library record `libfile_8efa0bc4d1d881919b2d97059e7c8a03`. SHA-256: `dbf4cc9667f51a02992ef93d03cebdfc59c16f666a34edcb86addce05e782441`.
- Archive register identifies confirmed numbered Code 2 lineage as V7 Sections 53–77, a disputed V7.1-labelled Section 78 supplement, and V8.0 Sections 79–118.
- V7 and V8 are described as recovered working documents, not institutionally approved; V8 explicitly lacks external validation and operational implementation.
- Code 001 Sections 1–52 are quarantined from Code 2 lineage by the archive register's current evidence analysis. Section 43/24 AI streams and historical V1–V6 claims remain subject to boundary decision.
- Framework B is associated with Code 2; Framework A is separately identified in the workbook as a distinct framework and not Code 2.
- **Determination:** the Code 2 archive/version-control pack is recovered and inspected. This does not establish a completed MATRIX 5 charter, exact division schedule, appointment or operational release.

### CODE 7 / ORION — MATRIX 4
**Recovered:** `MATRIX1_CODE7_Founding_Establishment_Dossier_v1.0.docx` (Library record `libfile_7c7d8726665881919ef8f9c1e2e586b8`), `MATRIX1_CODE7_Establishment_Mobilisation_Register_v1.0.docx` (Library record `libfile_2a882610fa888191bd366894d4266fb8`), and `ORION_Stage_2_Operational_Registers_v1.0.xlsx` (Library record `libfile_a5e4dda7cad881918f1a086bbbc862be`).
- Dossier pages inspected show CODE 7/MATRIX 1 role boundaries and collaboration distinctions among CODE 7, MATRIX 1, originating codes, JOSE and OBE.
- ORION register search excerpts explicitly state role descriptions are proposed, no person is appointed by the workbook, and named assignees are unassigned/to designate. It also records reserved decisions and outstanding action/acceptance work.
- **Determination:** founding and mobilisation lineage is materially better evidenced than the prior Raid111-only review suggested. Formal adoption, accountable authority, appointments, action closure and routine operational acceptance remain unverified. CODE 7 is not automatically treated as a fully adopted MATRIX 4 operating institution merely because a dossier exists.

### MATRIX 8
**Recovered in Raid111:** `systems/matrix-08/README.md`, `governance/constitution-ratification-record.md`, `registers/register-catalogue.md`, `architecture/digital-infrastructure-baseline.md`, and `implementation/implementation-status.md`.
- README records Constitution V1.0, M8-RAT-001, 12 December 2026, five schedules, 20 divisions and six governance offices.
- The README itself states that exact division titles, governance-office titles and constitutional provisions must be imported from the ratified source document, not reconstructed.
- The complete original ratified source document and all five schedules were not recovered/authenticated in the Library search performed for this update.
- **Determination:** ratification is recorded in the repository; complete originating source-pack authentication remains open. Preserve identity and ratification record; do not regenerate the Constitution.

## 3. Primary-source gaps still open

| Target | Evidence located | What is still required |
|---|---|---|
| CODE 6 / MATRIX 1 | MATRIX 1 handbook and README; CODE 6 profile | CODE 6 originating charter, competent allocation/non-allocation decision, authenticated 20-division schedule |
| CONTENT V2 / MATRIX 2 | CONTENT workflow direction, earlier framework references and eight workflow scope | Original CONTENT V2 master instrument, approval record, exact 15-division schedule, formal allocation decision |
| CODE 4 / MATRIX 2 vs MATRIX 7 | CODE 4 profile and conflicting MATRIX 2/MATRIX 7 records | Originating CODE 4 instrument and competent allocation decision; preserve conflict until decided |
| CODE 5 / MATRIX 7 | CODE 5 identity profile and 15-division count in consolidation handbook | Primary charter, approval, owner/version register and exact division schedule |
| CODE 7 / MATRIX 4 | Founding dossier, mobilisation register, ORION operational registers | Original adoption decision, competent authority, final terms of reference and appointments |
| MATRIX 8 | Ratification record and repository workspace | Complete original Constitution V1.0 and all five ratified schedules, with provenance and integrity checks |
| CODE 001 / MATRIX 6 | V1–V6 scope records, Release 0.5 workbook, later Release 0.11 content index | Canonical consolidated V1–V5 and V6 primary binaries; approval/acceptance record; controlled import of full source set |
| CODE 2 / MATRIX 5 | V7 source, V1.4 archive register, V8 references and section map | Canonical V8 source binary, Section 78 resolution, Section 43 ownership decision, primary charter/adoption and division schedule |

## 4. Controlled-import state

The two inspected workbooks and Code 2 V7 source were materialized locally and hashed. The Library records remain intact. This branch records their metadata, content findings and digests, but does not yet contain binary copies of those originals. The source documents are therefore **recovered and inspected**, while **binary repository accession remains pending**.

For each binary accession, record: original Library file ID and version ID; filename; MIME type; byte size; SHA-256; source/owner; access and rights basis; destination path; importer; import date; and a post-upload hash comparison. Preserve originals read-only. Do not treat duplicate Library copies as separate releases until byte-level comparison is complete.

## 5. Required next steps

1. Complete byte-level duplicate comparison and controlled binary accession for CODE 001 V1–V6 and Code 2 V7/V8 source sets.
2. Retrieve CODE 6, CONTENT V2, CODE 5 and MATRIX 8 originals from their originating records or owner-controlled archives.
3. Record CODE 7 adoption lineage separately from the dossier's working status.
4. Route CODE 4/5/6 allocation disputes through the competent MK decision process; no automatic correction.
5. Retain missing evidence as NOT LOCATED / NOT AUTHENTICATED, not as proof of non-existence.

**Status:** Recovery advanced. No constitution, allocation, division schedule, appointment, permission or production deployment changed.
