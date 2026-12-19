#!/usr/bin/env python3
"""Build Word and PDF derivatives for active Markdown records in RAID111."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
WORD_DIR = DIST / "word"
PDF_DIR = DIST / "pdf"

ACTIVE_ROOTS = (
    "archive", "audit", "docs", "governance", "integrations", "matrices",
    "obejosematrix", "operations", "projects", "registers", "schemas",
    "source-evidence", "systems", "teams", "templates",
)
ROOT_MARKDOWN = ("README.md", "MK-SYSTEM.md")


def pandoc_command(source: Path, target: Path, pdf: bool) -> list[str]:
    command = [
        "pandoc", str(source),
        "--from=gfm+pipe_tables+tex_math_dollars",
        "--to=latex" if pdf else "--to=docx",
        "--standalone", "--toc", "--number-sections",
        f"--resource-path={ROOT}:{source.parent}",
        "-V", "lang=en",
    ]
    if pdf:
        command.extend([
            "--pdf-engine=xelatex",
            "-V", "geometry:margin=0.8in",
            "-V", "mainfont=DejaVu Sans",
            "-V", "monofont=DejaVu Sans Mono",
        ])
    command.extend(["-o", str(target)])
    return command


def main() -> int:
    if subprocess.run(["pandoc", "--version"], capture_output=True).returncode != 0:
        print("ERROR: Pandoc is not installed.", file=sys.stderr)
        return 2
    if subprocess.run(["xelatex", "--version"], capture_output=True).returncode != 0:
        print("ERROR: XeLaTeX is not installed.", file=sys.stderr)
        return 2

    sources: set[Path] = {
        ROOT / name for name in ROOT_MARKDOWN if (ROOT / name).is_file()
    }
    for folder in ACTIVE_ROOTS:
        base = ROOT / folder
        if base.exists():
            sources.update(path for path in base.rglob("*.md") if path.is_file())

    sources = {
        path for path in sources
        if "dist" not in path.relative_to(ROOT).parts
        and "node_modules" not in path.parts
    }
    ordered = sorted(sources, key=lambda path: path.relative_to(ROOT).as_posix())
    if not ordered:
        print("ERROR: No eligible Markdown sources were found.", file=sys.stderr)
        return 2

    failures: list[tuple[str, str]] = []
    successes: list[tuple[str, str, str]] = []
    for source in ordered:
        relative = source.relative_to(ROOT)
        stem = relative.with_suffix("")
        word_target = WORD_DIR / stem.with_suffix(".docx")
        pdf_target = PDF_DIR / stem.with_suffix(".pdf")
        word_target.parent.mkdir(parents=True, exist_ok=True)
        pdf_target.parent.mkdir(parents=True, exist_ok=True)

        for label, target, is_pdf in (
            ("Word", word_target, False), ("PDF", pdf_target, True)
        ):
            result = subprocess.run(
                pandoc_command(source, target, is_pdf),
                cwd=ROOT, text=True, capture_output=True,
            )
            if result.returncode:
                detail = (result.stderr or result.stdout or "Unknown Pandoc error").strip()
                failures.append((relative.as_posix(), f"{label}: {detail[-2500:]}"))
                print(f"FAILED {label}: {relative}")
            else:
                print(f"OK {label}: {relative} -> {target.relative_to(DIST)}")
        if word_target.exists() and pdf_target.exists():
            successes.append((
                relative.as_posix(),
                word_target.relative_to(DIST).as_posix(),
                pdf_target.relative_to(DIST).as_posix(),
            ))

    report = [
        "# MK-DPPS Build Report", "",
        f"- Eligible Markdown sources discovered: {len(ordered)}",
        f"- Complete source pairs generated: {len(successes)}",
        f"- Conversion failures: {len(failures)}", "",
        "## Generated documents", "",
        "| Source Markdown | Word output | PDF output |",
        "|---|---|---|",
    ]
    report.extend(f"| `{src}` | `{docx}` | `{pdf}` |" for src, docx, pdf in successes)
    if failures:
        report.extend(["", "## Failures", ""])
        report.extend(f"- `{src}` — {message}" for src, message in failures)
    DIST.mkdir(parents=True, exist_ok=True)
    (DIST / "BUILD-REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Discovered {len(ordered)} sources; {len(failures)} conversion failures.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
