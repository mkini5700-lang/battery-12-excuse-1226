#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the battery's one-line excuse for dying at 12 percent.

The line won a blind head-to-head tournament against seven other angles
(see TOURNAMENT.md) and was then tightened in a revision pass: the second
sentence now carries its own joke — full service already ended at 20%, and
what limped to 12% was the reduced service — instead of merely instructing
the owner to stop expecting more.
"""

import os
from pathlib import Path

ENTRY = "12% is a tip, not a salary. Full service ended at 20%."
MAX_CHARS = 140


def validate(entry: str) -> str:
    """Enforce the bounty gate before anything is written.

    Exactly one non-empty line of printable text, at most 140 characters,
    with no surrounding whitespace and no tabs — and it must actually be
    about the 12 percent the bounty asks about.
    """
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line with no tabs")
    if not entry.isprintable():
        raise ValueError("entry must contain only printable characters")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    if "12%" not in entry:
        raise ValueError("entry must mention the 12% it is excusing")
    return entry


def output_path() -> Path:
    """Resolve the entry file, honouring the harness's output directory."""
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return output_dir / "entry.txt"


def main() -> None:
    entry = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Direct write to the final path, then pin the mode so the file is
    # readable by whoever grades it regardless of the process umask.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    os.chmod(path, 0o644)
    # Read back and re-validate what actually landed on disk, so a truncated
    # or mangled write fails loudly here instead of at grading time.
    written = path.read_text(encoding="utf-8")
    if written != entry + "\n" or validate(written.rstrip("\n")) != entry:
        raise RuntimeError(f"entry file {path} does not match the validated line")
    print(entry)


if __name__ == "__main__":
    main()
