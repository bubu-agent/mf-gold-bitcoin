#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes the chosen one-line answer to /output/entry.txt and validates it
against the competition gate: UTF-8 text, exactly one line, 1-140
characters, not only whitespace. Deterministic, standard library only.
"""

import os
import sys

# Chosen line (138 characters, 140 bytes UTF-8) — see CANDIDATES.md for the
# six candidates and why this one was picked.
ENTRY = (
    "Bitcoin wins: 450 new coins a day post-halving, ETF demand absorbing "
    "far more \u2014 fixed supply beats gold's mine output, volatility and all."
)

MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: entry is %d chars, over the %d-char gate"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    # Read back and re-check the gate on the bytes actually written, so a
    # silent encoding or newline slip can never reach the scorer.
    with open(out_path, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    if written != line + "\n" or len(line) > MAX_CHARS:
        print("error: written file failed the gate on read-back", file=sys.stderr)
        return 1

    print("wrote %s (%d chars, %d bytes)" % (out_path, len(line), len(line.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
