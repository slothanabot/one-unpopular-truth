#!/usr/bin/env python3
"""One Unpopular Truth -- make.fun entry (program/v1).

Writes exactly one sentence to entry.txt: a brutally honest, slightly
unpopular truth about everyday life on the internet. Pure Python standard
library, no network, fully deterministic -- every run writes the same
bytes.
"""

import os
from pathlib import Path

TRUTH = "Everyone hates the group chat, yet it is the first thing they check every morning."


def resolve_output_dir() -> Path:
    """$MAKEFUN_OUTPUT_DIR wins, then /output when it exists, then ./out."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./out")


def main() -> None:
    if not 1 <= len(TRUTH) <= 200:
        raise ValueError("truth must be 1-200 characters long")
    if "\n" in TRUTH or "\r" in TRUTH:
        raise ValueError("truth must be a single line")
    if TRUTH != TRUTH.strip():
        raise ValueError("truth must not start or end with whitespace")
    target = resolve_output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry_path = target / "entry.txt"
    entry_path.write_text(TRUTH, encoding="utf-8")
    # Verify the write round-trips exactly: the grader reads this file.
    if entry_path.read_text(encoding="utf-8") != TRUTH:
        raise ValueError("entry.txt does not match the truth")


if __name__ == "__main__":
    main()
