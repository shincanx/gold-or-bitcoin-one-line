#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Reads the entry line from entry.txt next to this file and hands it to the
grader by writing it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Also prints it. Deterministic: no network, no dependencies, no randomness.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_line() -> str:
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    lines = text.splitlines()
    assert len(lines) == 1, "entry.txt must hold exactly one line"
    line = lines[0].strip()
    assert line, "entry line must not be empty"
    return line


def main() -> None:
    line = load_line()
    out_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip check: what the grader reads must be exactly the line.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == line, "entry.txt round-trip mismatch"
    print(line)


if __name__ == "__main__":
    main()
