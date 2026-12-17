# EASTBLUE — Automation Workflow Findings

**Finding ID:** EB-FND-AUTO-001  
**Status:** Path-filter correction committed; EASTBLUE static validation passed; document-build workflow execution still pending  
**Severity:** Moderate — repository document-build workflow reliability

## Observation

The existing `.github/workflows/build-mk-documents.yml` contained a literal escaped newline sequence between the `archive/**/*.md` and `audit/**/*.md` path filters. The two intended YAML list entries were therefore joined on one line, risking workflow parse or trigger failure.

## Correction proposed

The EASTBLUE automated-validation branch restores the path filters as separate YAML list entries. The correction does not change permissions, build commands, artifacts or document scope.

## Verification required

- The EASTBLUE register-validation workflow completed successfully on the PR head commit (run 49946858528, 17 December 2026).
- The existing MK document-build workflow did not run in this PR; its own build execution remains unverified.
- After merge, trigger the document-build workflow on a relevant change or by an authorized manual dispatch and inspect its result before closing this finding.
- The successful EASTBLUE static-validation job does not establish that the document-build workflow has passed.

## Boundary

This is a repository configuration finding. No production system, MATRIX code or runtime service was accessed.
