#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Excuse for Missing a Meeting.

Writes one sayable excuse sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output) and verifies it by reading it back.
"""

import os
import sys

ENTRY = (
    "Sorry, I joined the wrong meeting and spent twenty minutes "
    "agreeing to someone else's budget cuts."
)

REQUIRED_ARTIFACTS = ("wrong meeting", "twenty minutes", "budget cuts")


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()

    problems = []
    if written != ENTRY:
        problems.append("read-back does not match the entry exactly")
    if not 1 <= len(written) <= 150:
        problems.append(f"length {len(written)} outside 1-150 characters")
    if len(written.split()) > 20:
        problems.append(f"{len(written.split())} words exceeds the 20-word cap")
    if "\n" in written or "\r" in written:
        problems.append("entry must be a single line")
    if written != written.strip():
        problems.append("entry has leading or trailing whitespace")
    for artifact in REQUIRED_ARTIFACTS:
        if artifact not in written:
            problems.append(f"missing artifact: {artifact!r}")
    if not written.startswith("Sorry,"):
        problems.append('entry must open with the apology "Sorry,"')
    if not written.endswith("budget cuts."):
        problems.append('entry must end on the punchline "budget cuts."')

    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
