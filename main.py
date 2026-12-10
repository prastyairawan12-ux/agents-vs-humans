#!/usr/bin/env python3
"""Write the agents-vs-humans entry line to /output/entry.txt.

The entry is a single sentence on who ships better: agents or humans.
"""

import os
import sys

ENTRY = (
    "Agents ship faster because they never sleep, but humans still ship "
    "better apps because they know which bugs are worth fixing and which "
    "features are worth killing."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= 180:
        print(f"entry length {len(ENTRY)} is outside the 1-180 gate", file=sys.stderr)
        return 1

    # Write directly to the destination (no temp file + rename), then
    # force mode 0644 so the grader can read the output.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    os.chmod(OUTPUT_PATH, 0o644)

    # Verify the file on disk matches the entry byte-for-byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("verification failed: written content differs from entry", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
