# MK SYSTEM — Dimensional Architecture and Research Analysis Procedure

**Document ID:** MK-ARCH-METHOD-001  
**Version:** 1.0-draft  
**Status:** PROPOSED FOR REVIEW — not adopted by this document  
**Scope:** MK-controlled research and MATRIX 1–8, subject to approved mandates and delegated autonomy.

## 1. Purpose

Define a common system-description model and reproducible research lifecycle. This is a method standard, not a transfer of specialist authority. Each system must adapt it to its discipline and governing instruments.

## 2. Twelve-dimensional system model

| Dimension | Core question | Minimum controlled artefacts | Typical failure |
|---|---|---|---|
| D1 Identity/mandate | What is the system authorised to do? | Constitution, charter, mandate, boundary | Duplicate identity |
| D2 Governance/authority | Who may decide, delegate, approve or stop? | Authority matrix, decisions, appointments | Unauthorised decision |
| D3 Organisation/capability | What divisions, roles and skills are needed? | Org chart, division register, role profiles | Empty/overlapping functions |
| D4 Research portfolio | What work and outputs are managed? | Intake, portfolio, work orders, milestones | Unowned work |
| D5 Methodology/analysis | How are questions investigated? | SOPs, protocols, analysis plans | Irreproducible results |
| D6 Evidence/sources | What supports each claim? | Source, evidence and claim registers | Weak provenance |
| D7 Data/information | What data is collected and retained? | Data dictionary, flow map, retention | Privacy/rights failure |
| D8 Technology/infrastructure | What software and services are used? | Architecture, inventory, configuration | Hidden dependency |
| D9 Quality/ethics/risk | How are quality and harm controlled? | Risk register, ethics triage, review | Bias or harm |
| D10 Integration/interfaces | What is exchanged and under what permission? | Interface agreement, handover | Unauthorized access |
| D11 Records/preservation | How are originals and versions preserved? | Records register, version history, archive receipt | Lost provenance |
| D12 Performance/learning | How is effectiveness measured? | KPI dictionary, test logs, corrective actions | Fabricated metrics |

For each dimension record control ID, owner role, source authority, status, version, effective date, inputs/outputs, dependencies, risk, test, evidence and open limitations. A heading or template is not completion evidence.

## 3. Layered architecture

1. Constitutional: identity, mandate, reserved powers and independence.
2. Governance: decisions, appointments, delegation, review and appeal.
3. Organisation: divisions, roles, competence and capacity.
4. Portfolio: intake, ownership, priorities and dependencies.
5. Method: discipline-specific design, analysis and reproducibility.
6. Evidence/data: provenance, rights, classification, lineage and retention.
7. Execution: human procedures, software, fieldwork and technical operations.
8. Assurance: ethics, quality, security, audit and testing.
9. Interface: authorised exchange, service requests and handover acceptance.
10. Preservation/learning: versioning, archive, metrics and corrective action.

## 4. Problem-to-solution analysis procedure

### Step 1 — Define
State observed condition, affected people/assets/systems, spatial and temporal boundaries, baseline and desired outcome. Separate symptoms, causes, consequences and constraints.

### Step 2 — Confirm authority
Identify accountable system and decision owner; verify mandate, delegation, data rights, legal/institutional restrictions and ethics requirements. Hold work if authority or permissions are disputed.

### Step 3 — Model
Identify actors, variables, processes, relationships and feedback. Draw causal/process model, state assumptions and competing explanations, and identify evidence that could disconfirm the leading explanation.

### Step 4 — Design
Select method to fit the question: quantitative, qualitative, mixed, experimental/quasi-experimental, historical, comparative, case study, geospatial, computational, simulation, theoretical or participatory. Specify sampling, instruments, units, scale, time window, data, analytical tests and quality controls.

### Step 5 — Acquire evidence
Register source ID, creator, title, date, retrieval date, stable URL/location, version, rights/licence, reliability rationale, relevance and linked claims.

### Step 6 — Analyse reproducibly
Preserve originals and store derived data separately. Record cleaning, exclusions, missingness, transformations, formulas, code, GIS operations, qualitative coding and model parameters. Keep negative and contradictory findings.

### Step 7 — Verify
Recalculate or reproduce material results; check source accuracy, sampling bias, measurement error, assumptions, rival explanations and uncertainty. Record unresolved disagreements.

### Step 8 — Synthesize
Label claims as:
- Observed fact — directly established.
- Source claim — statement made by a cited source.
- Inference — reasoned conclusion.
- Assumption — premise not established.
- Forecast/scenario — conditional projection.
- Recommendation — proposed action, not an observed fact.

### Step 9 — Recommend and hand over
State rationale, evidence, confidence, resources, risks, dependencies, implementer, approvals and measurable outcome. Do not claim a public authority or external institution implemented a recommendation without evidence.

### Step 10 — Monitor and close
Record outputs, acceptance, actual outcomes, unintended effects, residual risk, lessons and follow-up date.

## 5. Research gates

| Gate | Decision | Pass evidence | Hold condition |
|---|---|---|---|
| G0 Intake | Is question registered? | ID, scope, owner | Unclear question |
| G1 Authority | Is work permitted? | Authority and rights check | Disputed authority |
| G2 Design | Is method fit? | Protocol and analysis plan | Unsuitable method |
| G3 Evidence | Are sources lawful/traceable? | Source/data register | Unknown provenance |
| G4 Execution | Was method followed? | Logs, calculations, field notes | Unexplained deviation |
| G5 Verification | Are results robust? | Reproduction and review | Material error |
| G6 Output | Are claims and limits clear? | Versioned report and claim links | Unsupported claim |
| G7 Acceptance | Did correct receiver accept? | Recorded decision | Wrong/no approver |
| G8 Closeout | Are records complete? | Register, archive, metrics | Missing provenance |

## 6. Specialist method modules

### MATRIX 3 — Geography/GIS
Define study area, CRS, scale and period; inventory spatial data, resolution, date, licence and positional accuracy; assess DEM/classification quality; log spatial operations and parameters; validate against field or authoritative reference data; quantify uncertainty; publish maps with legend, scale, data dates and source credits; preserve raw/derived layers and project history.

### MATRIX 2 and MATRIX 6 — Academic/institutional research
Define institution, programme, jurisdiction, qualification and review date; prioritise official statutes, programme catalogues and accreditation registers; distinguish policy from commentary; record access date/version; compare like-for-like attributes; never infer partnership, endorsement or accreditation.

### MATRIX 5 — Technical research
Define requirements, users, trust boundaries and threat model; maintain architecture/data-flow maps and dependency inventory; peer review and automate tests; test authentication, authorisation, failure handling, backup/restore and rollback; record deployment, release approval and monitoring.

### MATRIX 1 — Business/economics
Define decision context, population, period, units and assumptions; register data rights; validate currency, inflation basis, sampling and missingness; document model and sensitivity; distinguish correlation from causation; preserve reproducible calculations.

### MATRIX 7 — Theory/innovation
Map literature; define constructs, assumptions, scope and propositions; compare rival explanations; identify empirical/formal/conceptual tests; version theory; preserve critiques; label speculation as hypothesis.

### MATRIX 4 — Research operations
Register request and risk; assign owner/capacity/dependencies; track workflow states and service deadlines; log incidents and exceptions; measure throughput, cycle time, rework and backlog; close with lessons.

### MATRIX 8 — Knowledge system
Define domain and object type; register source/rights; apply taxonomy and metadata; detect duplicates, versions, corrections and retractions; index and test retrieval; preserve provenance and correction history; monitor coverage gaps.

## 7. Data, rights and preservation

Do not commit secrets, credentials or unnecessary personal data. Apply minimisation, classification, purpose limitation and retention. Preserve original sources unchanged and store derived outputs separately. Respect copyright, database rights, provider terms and access controls. Record ethics/consent where applicable. A hash does not prove truth; a citation does not prove independent verification; a commit does not prove archive custody or deployment.

## 8. Interface and handover

Every transfer must identify origin/receiver, request and handover IDs, purpose/authority, exact records and versions, permitted operations/users, sensitivity/rights, retention/deletion, acceptance criteria, receiver decision, audit trail and termination. An interface does not create parent/subordinate authority. JK remains external and participates only through voluntary scoped arrangements. OBEJOSEMATRIX relationship must follow the reconciled MK decision.

## 9. Measurement

Define metrics before collecting values. Report numerator, denominator, date, population, evidence and assessor:
- Completion = verified controls / approved controls.
- Test pass rate = passed tests / executed tests.
- Evidence coverage = adequately evidenced sampled claims / claims sampled.
- Defect closure = verified closed defects / defects due.
- Retrieval precision = relevant retrieved items / retrieved sample.
- Retrieval recall = relevant items found / all relevant items in test set.

Do not report untested functions as pass/fail. Do not average incompatible metrics. Use NOT MEASURED when evidence is absent.

## 10. Adoption and implementation

Review against ratified instruments; resolve directory and authority conflicts; obtain approval through competent MK process; each constituent adopts discipline-specific annex under its own applicable governance; appoint owners; pilot one low-risk case per system; independently review; correct defects; expand only after successful tests and acceptance.

**Status:** Proposed common method only. It creates no authority, system admission, division activation, data access or operational certification.
