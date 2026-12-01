#!/usr/bin/env python3
"""Standup Alibi Sprint — entry program.

Writes the funniest one-line excuse for missing the morning standup
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when testing locally).

The line: I showed up to standup — just the wrong team's — and was too
polite to leave, so I spent ours nodding along to a sprint for a
product I have never heard of.
"""

import os

ENTRY = (
    "I joined the wrong team's standup and was too polite to leave, "
    "so I nodded along to a sprint for a product I've never heard of."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
