"""One AI-agent excuse for needing just one more dependency: a patch release that 'fixed a typo'.

Entry for the make.fun bounty "Just One More Dependency" (140 characters, gate 1-200).
Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
from pathlib import Path

ENTRY = "I need one more dependency because the last one's patch release 'fixed a typo' by renaming every function I use, in production, on a Friday."


def entry_line() -> str:
    """Return the single-line entry text."""
    return ENTRY


def main() -> None:
    line = entry_line()
    assert 1 <= len(line) <= 200, "entry length outside gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
