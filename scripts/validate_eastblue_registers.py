#!/usr/bin/env python3
"""Static integrity checks for EASTBLUE registers; never tests live system runtime."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EASTBLUE = ROOT / "EASTBLUE"

REQUIRED_FILES = (
    "README.md",
    "registers/raid111-code-inventory-baseline.md",
    "registers/code-duty-and-project-status-register.md",
    "registers/code-activity-and-contribution-dashboard.md",
    "registers/project-contribution-and-acceptance-register.md",
    "registers/code-duty-test-catalogue.md",
    "registers/matrix-08-implementation-assurance-checklist.md",
    "registers/corrective-action-and-retest-register.md",
    "procedures/code-duty-assurance-procedure.md",
    "procedures/automated-register-validation.md",
)

EXPECTED_CODES = {f"CODE-{n:03d}" for n in (1, 2, 3, 4, 5, 6, 7, 8)}
EXPECTED_M8_WORKSTREAMS = {f"M8-A{n:02d}" for n in range(1, 16)}
EXPECTED_ACTIONS = {f"EB-ACT-{n:03d}" for n in range(1, 16)}


def read(relative: str) -> str:
    path = EASTBLUE / relative
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def table_row_for(text: str, identifier: str) -> str | None:
    for line in text.splitlines():
        if line.lstrip().startswith("|") and identifier in line:
            return line
    return None


def main() -> int:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (EASTBLUE / relative).is_file():
            fail(errors, f"Missing required EASTBLUE file: {relative}")

    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1

    status = read("registers/code-duty-and-project-status-register.md")
    inventory = read("registers/raid111-code-inventory-baseline.md")
    projects = read("registers/project-contribution-and-acceptance-register.md")
    duties = read("registers/code-duty-test-catalogue.md")
    m8 = read("registers/matrix-08-implementation-assurance-checklist.md")
    actions = read("registers/corrective-action-and-retest-register.md")
    readme = read("README.md")

    # Every legacy code must appear in the populated portfolio status table.
    status_rows = {
        code: table_row_for(status, code)
        for code in EXPECTED_CODES
    }
    for code, row in status_rows.items():
        if row is None:
            fail(errors, f"{code} is missing from the status register table.")
            continue
        if code == "CODE-003" and not (
            "TERMINATED" in row and "READ-ONLY" in row
        ):
            fail(errors, "CODE-003 must remain explicitly TERMINATED / READ-ONLY.")
        if "ACTIVE — VERIFIED" in row or "ACTIVE - VERIFIED" in row:
            if any(token in row for token in ("UNKNOWN", "NOT TESTED", "not verified", "unverified")):
                fail(errors, f"{code} claims ACTIVE — VERIFIED despite unresolved status in the same row.")

    if re.search(r"\|\s*CODE-009\s*\|", status):
        fail(errors, "MATRIX 8 must not be represented as a fabricated CODE-009.")

    # The documentary baseline must explicitly separate runtime from duty testing.
    for code in EXPECTED_CODES - {"CODE-003"}:
        row = table_row_for(inventory, code)
        if row is None:
            fail(errors, f"{code} is missing from the initial inventory baseline.")
        elif "UNKNOWN" not in row and "PARTIALLY" not in row:
            fail(errors, f"{code} inventory row lacks an explicit unverified/runtime qualification.")

    for code in EXPECTED_CODES:
        if code not in duties:
            fail(errors, f"Duty test catalogue does not mention {code}.")

    # Check MATRIX 8 workstream coverage without inferring deployment.
    found_m8 = set(re.findall(r"\bM8-A\d{2}\b", m8))
    missing_m8 = sorted(EXPECTED_M8_WORKSTREAMS - found_m8)
    if missing_m8:
        fail(errors, "MATRIX 8 checklist missing workstreams: " + ", ".join(missing_m8))

    # Action IDs must be unique and the initial 15-action baseline must be present.
    found_actions = re.findall(r"\bEB-ACT-\d{3}\b", actions)
    duplicates = sorted({item for item in found_actions if found_actions.count(item) > 1})
    if duplicates:
        fail(errors, "Duplicate corrective-action IDs: " + ", ".join(duplicates))
    missing_actions = sorted(EXPECTED_ACTIONS - set(found_actions))
    if missing_actions:
        fail(errors, "Corrective-action register missing IDs: " + ", ".join(missing_actions))

    # Project crosswalk must distinguish evidence from acceptance.
    for phrase in ("Repository presence", "Output verified", "Accepted", "Operational contribution"):
        if phrase not in projects:
            fail(errors, f"Project register is missing evidence-state definition: {phrase}")
    if "No university findings accepted as verified" not in projects:
        fail(errors, "CGN 201 entry must retain its explicit no-accepted-findings qualification.")

    # README must index all companion registers so the controls remain discoverable.
    for filename in (
        "project-contribution-and-acceptance-register.md",
        "code-duty-test-catalogue.md",
        "matrix-08-implementation-assurance-checklist.md",
        "corrective-action-and-retest-register.md",
    ):
        if filename not in readme:
            fail(errors, f"EASTBLUE README does not index {filename}.")

    # Verify Luffy-local authority boundaries directly in the ratified East Blue charter.
    charter = (EASTBLUE / "governance/core-system-authorization-charter.md").read_text(encoding="utf-8")
    for safeguard in (
        "does not grant East Blue ownership",
        "MK governance is not established or seeded",
        "hold and escalation",
    ):
        if safeguard not in charter:
            fail(errors, f"East Blue charter is missing authority-boundary safeguard: {safeguard}")

    if errors:
        print("EASTBLUE static register validation: FAILED")
        for item in errors:
            print(f" - {item}")
        return 1

    print("EASTBLUE static register validation: PASSED")
    print(f" - Required documents present: {len(REQUIRED_FILES)}")
    print(f" - Historical code identities checked: {len(EXPECTED_CODES)}")
    print(f" - MATRIX 8 workstreams checked: {len(EXPECTED_M8_WORKSTREAMS)}")
    print(f" - Corrective-action IDs checked: {len(EXPECTED_ACTIONS)}")
    print(" - No live code execution, runtime health check, or production access performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
