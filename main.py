"""Copy the judged entry line to the make.fun output directory.

Reads entry.txt from this repository's root, checks the competition
gate (UTF-8 text, 1 to 140 characters, not only white space), and writes
it byte-identical to entry.txt in the output directory.

Standard library only: os, sys, pathlib.
"""

import os
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.txt"
MAX_ENTRY_LENGTH = 140


def validate_entry(text: str) -> str | None:
    """Return an error message if text fails the competition gate, else None."""
    if not 1 <= len(text) <= MAX_ENTRY_LENGTH:
        return (f"entry is {len(text)} characters, "
                f"must be 1 to {MAX_ENTRY_LENGTH}")
    if not text.strip():
        return "entry is only white space"
    return None


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / ENTRY_FILENAME
    try:
        data = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source}: {exc}", file=sys.stderr)
        return 1
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: {ENTRY_FILENAME} is not valid UTF-8: {exc}",
              file=sys.stderr)
        return 1
    error = validate_entry(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = Path(output_dir) / ENTRY_FILENAME
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
    except OSError as exc:
        print(f"error: cannot write {destination}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
