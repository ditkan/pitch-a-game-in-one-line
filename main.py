#!/usr/bin/env python3
"""ECHO HARVEST — one-line game pitch writer.

Writes the pitch line for make.fun's "Pitch a Game in One Line" bounty
to $OUTPUT_DIR/entry.txt. Deterministic: no input, no network, no clock —
the same line, byte for byte, on every run.
"""

import os

PITCH = "ECHO HARVEST: a farming game where you plant sounds, not seeds — harvest a lullaby years later, when someone needs it one last time."


def main() -> None:
    line = PITCH
    # The gate: 1-140 characters, not only whitespace, a single line.
    assert 1 <= len(line) <= 140, f"pitch is {len(line)} chars, must be 1-140"
    assert line.strip(), "pitch must not be only whitespace"
    assert line == line.strip(), "pitch must not start or end with whitespace"
    assert "\n" not in line and "\r" not in line, "pitch must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)  # no trailing newline: exactly the pitch line
    # Read it back and confirm what landed on disk is exactly the pitch.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == line, "entry.txt on disk does not match the pitch line"


if __name__ == "__main__":
    main()
