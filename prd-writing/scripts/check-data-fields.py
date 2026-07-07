#!/usr/bin/env python3
"""
check-data-fields.py — mechanical validator for the Data model table in a PRD.

Checks ONLY the deterministic rules from standards/data-field-standard.md:
field naming, allowed types, Required declared, enum lists values, timestamp
naming. It does NOT judge whether a field should exist — that's a judgment call
left to the PRD author and the quality rubric.

Usage:
    python scripts/check-data-fields.py prds/dino/DINO-042/prd.md

Exit code 0 = pass (or no data table found), 1 = problems found.
"""

import re
import sys
from pathlib import Path

ALLOWED_TYPES = {
    "string", "text", "integer", "decimal", "boolean", "timestamp",
    "date", "enum", "uuid", "json",
}
ARRAY_RE = re.compile(r"^array<\w+>$")
SNAKE_RE = re.compile(r"^[a-z][a-z0-9_]*$")
BOOL_PREFIXES = ("is_", "has_", "can_")


def find_data_table(body):
    """Locate the markdown table under the 'Data model & fields' section.
    Returns list of row-cell-lists (excluding header + separator), or None."""
    sec = re.search(
        r"^##\s+(?:\d+\.\s*)?Data model & fields\s*$(.*?)(?=^##\s|\Z)",
        body, re.MULTILINE | re.DOTALL,
    )
    if not sec:
        return None
    rows = []
    for line in sec.group(1).splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        rows.append(cells)
    if len(rows) < 2:
        return None
    # rows[0] = header, rows[1] = |---| separator
    if not all(set(c) <= set("-: ") for c in rows[1]):
        # second row isn't a separator; treat all but header as data
        return rows[1:]
    return rows[2:]


def check_row(cells):
    """cells: [name, type, required, description, constraints]. Return problem list."""
    problems = []
    if len(cells) < 3:
        return [f"row has too few columns: {cells!r}"]

    name, ftype, required = cells[0], cells[1].lower(), cells[2].lower()
    constraints = cells[4].lower() if len(cells) >= 5 else ""

    # placeholder/example rows
    if name in ("", "...", "field name"):
        return []

    # naming
    if not SNAKE_RE.match(name):
        problems.append(f"'{name}': not snake_case")

    # type
    if ftype not in ALLOWED_TYPES and not ARRAY_RE.match(ftype):
        problems.append(f"'{name}': type '{ftype}' not in allowed set")

    # required declared
    if required not in ("yes", "no"):
        problems.append(f"'{name}': Required must be 'yes' or 'no', got '{cells[2]}'")

    # boolean naming
    if ftype == "boolean" and not name.startswith(BOOL_PREFIXES):
        problems.append(f"'{name}': boolean should start with is_/has_/can_")

    # enum must list values
    if ftype == "enum" and "one of" not in constraints:
        problems.append(f"'{name}': enum must list values in Constraints (e.g. 'one of: ...')")

    # timestamp naming
    if ftype == "timestamp" and not name.endswith("_at"):
        problems.append(f"'{name}': timestamp should end with _at")

    return problems


def main():
    if len(sys.argv) != 2:
        print("usage: check-data-fields.py <prd.md>")
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"error: file not found: {path}")
        return 2

    body = path.read_text(encoding="utf-8")
    rows = find_data_table(body)
    if rows is None:
        print(f"PASS — no data field table found in {path} (nothing to validate).")
        return 0

    problems = []
    for cells in rows:
        problems.extend(check_row(cells))

    if problems:
        print(f"FAIL ({len(problems)} issue(s)) in {path}:")
        for p in problems:
            print(f"  - {p}")
        return 1

    print(f"PASS — all data fields in {path} obey the standard.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
