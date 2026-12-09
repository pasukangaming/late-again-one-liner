"""Late Again: The One-Line Excuse-Off.

Reads the one-line excuse from entry.txt, checks it is a single line of
1-140 characters, and prints it. Standard library only.
"""

import sys
from pathlib import Path

ENTRY_PATH = Path(__file__).with_name("entry.txt")
MAX_CHARS = 140


def load_excuse(path: Path = ENTRY_PATH) -> str:
    """Return the excuse line from *path*, without trailing newline."""
    text = path.read_text(encoding="utf-8")
    line = text.rstrip("\n")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    return line


def main() -> None:
    excuse = load_excuse()
    print(excuse)
    if "--count" in sys.argv[1:]:
        print(f"({len(excuse)} characters)", file=sys.stderr)


if __name__ == "__main__":
    main()
