# MK-CIRP Security, Privacy and Threat Model

**Document ID:** MK-CIRP-ENG-SEC-001  
**Version:** 0.1.0-draft  
**Status:** Preliminary threat model — not a security certification  
**Work package:** Phase 2 / Roadmap Stage 6  
**Scope:** Proposed MK-CIRP application and controlled evidence workflows

## 1. Purpose and limits

Identify principal security and privacy risks before software construction. This is a preliminary model based on the proposed architecture; it is not a penetration test, legal opinion, privacy assessment, or proof that controls exist.

No production credentials, source-system secrets, personal data, or protected evidence should be placed in this Luffy engineering branch.

## 2. Assets to protect

- MK constitutional and governance instruments.
- Audit scope and authority decisions.
- Evidence metadata and any separately authorised evidence copies.
- Findings, responses, appeals and corrective-action records.
- Identity, role and delegation records.
- Audit logs, reports and system configuration.
- Backup and recovery copies.
- Source repository links and integration tokens, if separately authorised in a future deployment.

## 3. Trust boundaries

1. User device to application session.
2. Identity provider to application.
3. Application services to structured database.
4. Application to evidence/object storage.
5. MK-CIRP to each MATRIX source repository.
6. Development/test/production environment boundaries.
7. MK-CIRP internal users versus audited-system respondents.
8. Application administrators versus audit reviewers and independent verifiers.

Every boundary requires authentication, authorization, logging and explicit data-flow rules.

## 4. Threat register

| ID | Threat | Impact | Proposed mitigation | Verification evidence |
|---|---|---|---|---|
| SEC-01 | Unauthorised account access | Confidential records exposed or altered | MFA, secure sessions, account lifecycle, rate limiting | Authentication tests and access review |
| SEC-02 | Excessive privileges | User sees or changes records outside scope | Least privilege, scoped roles, time-bound grants, periodic review | Role matrix and negative authorization tests |
| SEC-03 | Cross-MATRIX data leakage | Constituent confidentiality and autonomy compromised | Tenant/system scope enforcement, explicit evidence permissions | Cross-scope isolation tests |
| SEC-04 | Source repository write-through | Original records or code changed without authority | Read-only integration; separate write scopes prohibited by default | Integration permission inspection |
| SEC-05 | Evidence tampering | False or unreliable audit conclusions | Hashes where appropriate, append-only events, source version capture, dual review | Integrity and tamper-detection tests |
| SEC-06 | Insider misuse or conflict | Biased findings or unauthorised disclosure | Conflict declarations, separation of duties, independent review | Assignment and review records |
| SEC-07 | Secret leakage | Account compromise | No secrets in Git; managed secret storage; rotation and scanning | Secret scanning and configuration review |
| SEC-08 | Data over-collection | Privacy and confidentiality harm | Data minimisation, metadata-first, purpose limitation, retention controls | Data inventory and sampling |
| SEC-09 | Insecure upload or malicious file | Service compromise | File type/size validation, malware scanning, isolated processing | Upload security tests |
| SEC-10 | Injection or application flaws | Data compromise or service disruption | Parameterised queries, input validation, output encoding, dependency updates | SAST/DAST and code review |
| SEC-11 | Log alteration or deletion | Loss of accountability | Append-only event store, restricted admin access, independent backups | Log integrity and recovery tests |
| SEC-12 | Backup failure/ransomware | Irrecoverable records or outage | Encrypted, isolated backups; restore drills; retention policy | Dated restore report |
| SEC-13 | Misleading AI-generated conclusions | Unsupported or false findings | AI outputs labelled draft; source citation; mandatory human review | Reviewer sign-off and sampled quality review |
| SEC-14 | Availability attack or resource exhaustion | Service unavailable | Rate limits, quotas, monitoring and recovery plan | Load and resilience tests |
| SEC-15 | Incorrect recipient/report release | Confidential information disclosed | Recipient allowlists, classification checks, release approval | Report-release audit trail |
| SEC-16 | Unlawful or out-of-scope collection | Legal, contractual and institutional harm | Source-specific authorization and terms review; no bypass of controls | Access basis and scope record |

## 5. Proposed role model

These are logical permissions only; they do not appoint people or establish divisions.

- **System administrator:** technical configuration; no automatic authority to view all evidence or approve findings.
- **Audit planner:** create proposed engagement plans; cannot self-authorise scope.
- **Audit lead:** manage only assigned, authorised engagement.
- **Evidence reviewer:** access only evidence assigned within approved scope.
- **System respondent:** view and respond to issued findings for their own system/scope; cannot alter audit evidence.
- **Corrective-action owner:** submit implementation evidence; cannot independently verify own work.
- **Independent verifier:** retest assigned action; cannot verify work where a conflict exists.
- **Governance approver:** record decisions only within a valid delegation.
- **Read-only observer:** view explicitly released reports and dashboards.
- **Security operator:** administer security controls; access to content remains separately controlled.

Use time-bounded role assignments and periodic recertification. No default superuser should be able to silently alter audit history.

## 6. Minimum control baseline before pilot

- MFA for privileged and reviewer accounts.
- Individual accounts; no shared credentials.
- Least-privilege authorization and system-level scope checks.
- Secure secret storage; no tokens in repository or logs.
- Encryption in transit and at rest, with managed key lifecycle.
- Append-only audit events for access, export, state changes and approvals.
- Data classification, retention and secure disposal policy.
- Evidence upload validation and malware controls if uploads are enabled.
- Dependency and vulnerability management.
- Backup isolation and tested restore.
- Incident detection, escalation and response procedure.
- Independent security review and documented remediation.
- Explicit approval of hosting location, data flows and any external processors.

## 7. Privacy and evidence handling

- Collect only data relevant to an approved audit criterion.
- Prefer stable references and metadata over copying source documents.
- Record access basis, collection method, custodian, classification and retention.
- Restrict personal or sensitive information to specifically authorised reviewers.
- Do not place confidential evidence in public repositories or general-purpose issue trackers.
- Redact unnecessary personal data in reports.
- Record disclosures, exports and recipients.
- Define retention and deletion only through an approved schedule; preserve legal holds and source obligations.
- Do not bypass authentication, paywalls, DRM, technical restrictions or provider terms.

## 8. Security testing plan

Before pilot, conduct:
1. Authentication and session tests.
2. Role/permission positive and negative tests.
3. Cross-system data isolation tests.
4. Source connector read-only permission checks.
5. Input validation and upload tests.
6. Dependency and code scanning.
7. Audit-event integrity tests.
8. Backup restoration and disaster-recovery exercise.
9. Report/export authorization tests.
10. Independent review of critical and high findings.

Record test scope, environment, tester, date, evidence, defects, remediation and retest. No test may target an external system without separate written authorization.

## 9. Residual risks and approval gates

Open decisions include identity provider, hosting/data residency, data classification, retention, key management, incident owner, security owner, integration scope, backup objectives and independent test authority.

**Disposition:** Preliminary threat model for review. No security control is claimed implemented or effective solely because it is listed here.
