#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the worst sentence
a developer could hear in a code review — an approval that comes with
homework: squash a commit history made entirely of increasingly
desperate attempts to fix the same thing.
"""

import os

ENTRY = (
    "Approved, but please squash the 43 commits titled 'fix', "
    "'fix again', and 'actually fix this time'."
)

# The competition gates entry.txt at 1-280 characters; keep it tighter
# at 1-140 characters (line + newline), as in the earlier one-liners.
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
