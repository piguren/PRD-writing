#!/usr/bin/env python3
"""
check-completeness.py — mechanical completeness gate for a PRD.

Checks ONLY deterministic things: required frontmatter keys, required section
headings, and that no required section was left empty. It does NOT judge whether
the content is good — that's standards/quality-rubric.md (an LLM/human job).

Usage:
    python scripts/check-completeness.py prds/dino/DINO-042/prd.md

Exit code 0 = pass, 1 = problems found.
"""

import re
import sys
from pathlib import Path

REQUIRED_FRONTMATTER = [
    "title", "prd_id", "product", "status", "author", "created", "updated",
]

# Section heading text (must match standards/prd-template.md exactly).
REQUIRED_SECTIONS = [
    "Problem",
    "Goals & non-goals",
    "Solution overview",
    "Requirements",
    "Data model & fields",
    "User flows / interaction",
    "Scope boundaries",
    "Open questions",
    "Success metrics",
    "Dependencies & risks",
]

VALID_STATUS = {"draft", "in-review", "approved", "shipped", "deprecated"}
VALID_PRODUCT = {"dino", "apex"}


def split_frontmatter(text):
    """Return (frontmatter_dict, body). Frontmatter is a naive YAML key: value."""
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not m:
        return None, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, m.group(2)


def find_sections(body):
    """Map normalized heading text -> the content under it (until next ## heading)."""
    sections = {}
    # Match level-2 headings, optionally numbered: "## 1. Problem" or "## Problem"
    pattern = re.compile(r"^##\s+(?:\d+\.\s*)?(.+?)\s*$", re.MULTILINE)
    matches = list(pattern.finditer(body))
    for i, mt in enumerate(matches):
        name = mt.group(1).strip()
        start = mt.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        sections[name] = body[start:end].strip()
    return sections


def main():
    if len(sys.argv) != 2:
        print("usage: check-completeness.py <prd.md>")
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"error: file not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8")
    problems = []

    fm, body = split_frontmatter(text)
    if fm is None:
        problems.append("missing YAML frontmatter block (--- ... ---) at top of file")
        fm = {}

    for key in REQUIRED_FRONTMATTER:
        if not fm.get(key):
            problems.append(f"frontmatter: missing or empty key '{key}'")

    if fm.get("status") and fm["status"] not in VALID_STATUS:
        problems.append(
            f"frontmatter: status '{fm['status']}' not in {sorted(VALID_STATUS)}"
        )
    if fm.get("product") and fm["product"] not in VALID_PRODUCT:
        problems.append(
            f"frontmatter: product '{fm['product']}' not in {sorted(VALID_PRODUCT)}"
        )

    sections = find_sections(body)
    for want in REQUIRED_SECTIONS:
        if want not in sections:
            problems.append(f"missing required section: '## {want}'")
        elif len(sections[want]) < 10:
            problems.append(
                f"section '## {want}' looks empty — write 'N/A — reason' if intentional"
            )

    if problems:
        print(f"FAIL ({len(problems)} issue(s)) in {path}:")
        for p in problems:
            print(f"  - {p}")
        return 1

    print(f"PASS — {path} has all required frontmatter and sections.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
