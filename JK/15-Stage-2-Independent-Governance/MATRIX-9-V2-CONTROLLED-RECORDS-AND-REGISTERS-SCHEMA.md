# JK (formerly MATRIX 9) Version 2.0 — Controlled Records and Registers Schema

**Document ID:** M9-V2-REC-STD-001  
**Version:** 2.0.0  
**Status:** ADOPTED INTERNAL RECORDS-MANAGEMENT STANDARD — effective 17 December 2026
**Former name:** MATRIX 9  
**Adoption decision:** JK-OWNER-DEC-2026-12-17-003
**Date:** 15 December 2026

## 1. Records principles

JK maintains a documentary record separate from MK. Every record must be attributable, versioned, retrievable, access-controlled and retained according to its status and rights. Repository history supports traceability but does not replace formal approval evidence.

## 2. Core registers

### REG-01 — Constitutional and Governance Register
Fields: instrument ID; title; version; status; approving authority; approval decision; approval date; effective date; supersedes; repository path; review date.

### REG-02 — Office, Appointment and Delegation Register
Fields: appointment/delegation ID; office/role; appointee; competence evidence; powers; exclusions; term; effective date; reporting; conflict declaration; acceptance; status.

### REG-03 — Division and Workstream Register
Fields: division ID; directorate; scope; lead; assigned personnel; work plan; outputs; resources; risks; activation status; start/review dates.

### REG-04 — Project Register
Fields: project ID; title; discipline; qualification level; jurisdiction; project owner; lead; scope; outputs; approval; status; risk rating; dates; closure record.

### REG-05 — Source and Evidence Register
Fields: source ID; author/issuer; title; source type; version/date; authority; stable link/path; access date; rights; authentication status; evidence quality; project use; limitations.

### REG-06 — Framework Analysis and Transferability Register
Fields: framework ID; source ID; element; purpose; theory; method; evidence; strengths; gaps; risks; academic relevance; qualification fit; transfer decision; rationale; reviewer.

### REG-07 — Programme and Qualification Register
Fields: programme ID; title; discipline; target award; jurisdiction; framework level; awarding institution; regulatory basis; status; programme outcomes; credit/workload basis; approval evidence.

### REG-08 — Course and Curriculum Register
Fields: course ID; programme ID; title; prerequisites; credits/workload; CLOs; weekly content; teaching methods; assessments; topic-linked references; version/status.

### REG-09 — Quality Gate and Peer Review Register
Fields: project ID; gate; criterion; evidence; reviewer; competence; conflict declaration; result; conditions; actions; date; closure evidence.

### REG-10 — Ethics, Rights and Data Register
Fields: project ID; ethics screening; ethics approval body/reference; consent; privacy basis; data classification; retention; copyright/licence; permissions; AI-use disclosure; risk mitigation.

### REG-11 — Risk, Issue and Exception Register
Fields: ID; project/process; description; likelihood; impact; rating; owner; mitigation; due date; escalation; status; closure evidence.

### REG-12 — Decision and Amendment Register
Fields: decision ID; issue; options; evidence considered; decision-maker; authority basis; decision; rationale; date; effective date; affected instruments; review/appeal route.

### REG-13 — Publication and Release Register
Fields: artefact ID; title; version; author; rights; review status; approval; release channel; audience; publication date; correction/withdrawal status.

### REG-14 — Archive and Retention Register
Fields: record ID; file/path; classification; owner; access group; retention period; legal hold; archive date; checksum or integrity reference where available; disposal authority; retrieval test.

### REG-15 — Resource and Capability Register
Fields: project/division; staffing; competence; library resources; ICT; facilities; field/lab resources; finance; external support; gaps; mitigation; review date.

## 3. Document identification

Use stable IDs:
- Constitution: M9-CON-V2.
- Governance instruments: M9-GOV-[sequence].
- Divisions: M9-DIV-01 to M9-DIV-18.
- Projects: M9-PRJ-[year]-[sequence].
- Programmes: M9-PROG-[family]-[sequence].
- Courses: M9-COURSE-[programme]-[sequence].
- Sources: M9-SRC-[sequence].
- Decisions: M9-DEC-[date]-[sequence].
- Reviews: M9-REV-[project]-[sequence].

IDs are unique and never reused after closure or cancellation.

## 4. Controlled status vocabulary

**Draft** — being prepared.  
**Proposed** — submitted for decision.  
**Under Review** — formally undergoing review.  
**Owner Approved** — approved for internal JK use by the competent owner.  
**Ratified** — adopted under the documented constitutional procedure.  
**Active** — in operation with activation evidence.  
**Submitted Externally** — lodged with a competent external body.  
**Externally Approved** — supported by a formal external decision, with scope and date.  
**Conditional** — approved subject to recorded conditions.  
**Suspended** — temporarily inactive.  
**Superseded** — replaced by a valid successor.  
**Archived** — retained for historical or legal record.

A repository merge is not itself ratification, owner approval, active status or external approval.

## 5. Access classification

- Public: authorised for unrestricted publication.
- Internal: available to approved JK personnel.
- Confidential: restricted to named roles or project members.
- Restricted: sensitive personal, contractual, ethics or research data; store only in approved secure systems, not ordinary GitHub files.

## 6. Retention and disposal

Retention periods must be set according to legal, contractual, funder, university, ethics and research requirements. No record is deleted while subject to a legal hold, active dispute, audit need or required retention period. Disposal requires documented authority and evidence.

## 7. Minimum metadata on every controlled instrument

Title; document ID; version; status; owner/author; approving authority where applicable; creation date; effective date where applicable; change history; source/evidence links; access classification; review date; supersession relationship.