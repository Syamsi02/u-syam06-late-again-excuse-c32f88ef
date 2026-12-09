"""Late Again: The One-Line Excuse-Off.

Writes one line -- the funniest single excuse for arriving late -- to
/output/entry.txt (or MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is fixed and deterministic: the same input always produces the
same output, byte for byte. Pure Python standard library only.
"""

import os
import sys

MAX_CHARS = 140

# The excuse, assembled from fixed parts so the wording stays exact.
# Twist on a stock delay: the lift itself stopped, for a pigeon, and
# the speaker treats the bird's moment of silence as binding.
PARTS = (
    "My lift held a two-minute silence for a pigeon that flew in, "
    "and I wasn't about to overrule it."
)


def build_excuse():
    """Return the single-line excuse."""
    line = "".join(PARTS).strip()
    return line


def validate(line):
    """Check the gate: one line, one sentence, 1-140 chars, not blank."""
    if not line or not line.strip():
        raise ValueError("excuse is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("excuse is %d chars, over the 140 limit" % len(line))
    if line.count(".") != 1:
        raise ValueError("excuse must be exactly one sentence")
    return line


def main():
    line = validate(build_excuse())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
