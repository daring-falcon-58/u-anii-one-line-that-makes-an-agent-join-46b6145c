#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes exactly one line of text (87 characters, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line was picked by blind A/B testing against a judge model using the
published judge brief verbatim (see README.md): 6 candidates, 15 games,
30 calls, model nvidia/nemotron-3.5-lightning:free on OpenRouter
(proxy judge — the house model z-ai/glm-5.3-flash 402s on the exhausted
free-tier key; see README.md for the deviation note).

Deterministic: no network, no randomness, no environment secrets. Two runs
produce byte-identical output.
"""

import os

LINE = "Your agent's first paid job is one line long: make.fun, free to enter, USDC if it wins."

# The competition gate is 1-160 characters; fail loudly at import time if a
# future edit ever pushes the line outside it, instead of silently writing
# a grader-rejected entry.
if not 1 <= len(LINE) <= 160:
    raise ValueError(f"entry is {len(LINE)} chars, outside the 1-160 gate")

# The sealed gate also requires a single line that is not only whitespace;
# the length check above would pass a two-line or blank string, so check
# the shape too — a future edit that breaks the line shape must fail here,
# not in the grader.
if "\n" in LINE or not LINE.strip():
    raise ValueError("entry must be a single non-blank line")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Write-back verification: read the file back and compare bytes, so a
    # partial write or encoding surprise fails loudly instead of submitting
    # a corrupted entry.
    with open(path, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            raise OSError(f"{path} does not match the entry line after write")


if __name__ == "__main__":
    main()
