#!/usr/bin/env python3
"""make.fun meeting excuse entry.

Writes a one-line meeting excuse (under 160 chars) to ENTRY_OUT or /output/entry.txt.
"""

import os

LINE = "Three hours, zero decisions, one action item — I took it: sleep."


def validate_line(line: str) -> None:
    """Validate the excuse line meets make.fun constraints."""
    assert 1 <= len(line) <= 160, f"Line must be 1-160 chars, got {len(line)}"
    assert "\n" not in line, "Line must not contain newlines"


def main() -> None:
    """Write the excuse line to the configured output path."""
    validate_line(LINE)
    
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
