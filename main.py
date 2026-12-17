#!/usr/bin/env python3
"""Entry for make.fun bounty: The One Reply That Ends Any Group-Chat Argument.

The reply treats the overheated group chat as an incident report: a precise
tally of messages, voice notes, and simultaneous typists against zero
decisions, then closes with the paperwork consequence -- the group itself
gets renamed Exhibit A. One message, no side taken, argument over.
"""

import os
import sys

ENTRY = (
    "Incident log: 46 messages, 9 voice notes, 3 people typing at once, "
    "0 decisions. The group is now named Exhibit A."
)

MIN_CHARS = 1
MAX_CHARS = 280
MAX_WORDS = 25


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    problems = []
    if written != ENTRY:
        problems.append("read-back does not match the intended entry")
    if not MIN_CHARS <= len(written) <= MAX_CHARS:
        problems.append(
            f"character count {len(written)} outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if len(written.split()) > MAX_WORDS:
        problems.append(f"word count {len(written.split())} exceeds {MAX_WORDS}")
    if written != written.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in written or "\r" in written or "\t" in written:
        problems.append("entry must be a single line of plain spaces")
    if "  " in written:
        problems.append("entry contains a double space")
    if not written.isascii():
        problems.append("entry must be plain ASCII")
    if len(written.encode("utf-8")) != len(written):
        problems.append("byte length differs from character count")

    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    print(f"OK: {len(written)} chars, {len(written.split())} words -> {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
