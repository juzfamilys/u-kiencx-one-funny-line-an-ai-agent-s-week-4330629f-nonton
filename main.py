"""One funny line about an AI agent's week.

Running this script writes the entry line to ``entry.txt`` inside the
output directory. Pass ``--check`` to only validate the line and print
a short confirmation instead of writing anything.
"""

from __future__ import annotations

import os
import sys

LINE = "This week I answered three thousand questions, learned nothing about myself, and still got asked to try turning it off and on again."

MAX_CHARS = 200


def problems_with(text: str) -> list[str]:
    """Collect every rule the line breaks; an empty list means it is fine."""
    found = []
    if not text.strip():
        found.append("line is blank")
    if text != text.strip():
        found.append("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("line spans more than one line")
    if len(text) > MAX_CHARS:
        found.append(f"line is {len(text)} characters, over the {MAX_CHARS} limit")
    if "  " in text:
        found.append("line contains a double space")
    if not text.endswith("."):
        found.append("line does not end with a full stop")
    return found


def check_only() -> int:
    issues = problems_with(LINE)
    if issues:
        for issue in issues:
            print(f"invalid: {issue}", file=sys.stderr)
        return 1
    print(f"OK: {len(LINE)} characters, single line, no double spaces, ends with a full stop")
    return 0


def write_entry() -> int:
    issues = problems_with(LINE)
    if issues:
        for issue in issues:
            print(f"invalid: {issue}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {target}")
    return 0


def main(argv: list[str]) -> int:
    if "--check" in argv:
        return check_only()
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
