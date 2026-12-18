#!/usr/bin/env python3
"""Write the one-line entry to entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "At midnight I open the fridge to check if the cake behind the lettuce "
    "kept our secret, and the missing bite says the leak was me."
)


def output_directory() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def check_line(text: str) -> None:
    if not 1 <= len(text) <= 280:
        raise ValueError(f"line length {len(text)} is outside 1-280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be exactly one line")


def main() -> int:
    check_line(LINE)
    out_dir = output_directory()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    expected = LINE + "\n"
    target.write_text(expected, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != expected:
        raise RuntimeError("read-back verification failed: entry.txt differs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
