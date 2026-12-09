"""Late Again: The One-Line Excuse-Off.

Loads the one-line excuse from entry.txt, makes sure it is a single line
of between 1 and 140 characters, prints it to stdout, and also drops a
copy at <output dir>/entry.txt so the judge can find it. The output dir
comes from MAKEFUN_OUTPUT_DIR and falls back to /output; it is created
when it does not exist yet. Python 3.13, standard library only.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
LIMIT = 140


def read_excuse(source: Path = SOURCE) -> str:
    """Read and validate the excuse line held in *source*."""
    raw = source.read_text(encoding="utf-8")
    line = raw.strip("\r\n")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"excuse must be 1-{LIMIT} chars, got {len(line)}")
    return line


def output_dir() -> Path:
    """Directory the judge reads entry.txt from."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def publish(excuse: str, directory: Path | None = None) -> Path:
    """Write *excuse* to entry.txt inside *directory* and return the path."""
    target_dir = directory if directory is not None else output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(excuse + "\n", encoding="utf-8")
    return target


def main() -> None:
    excuse = read_excuse()
    publish(excuse)
    print(excuse)
    if "--count" in sys.argv[1:]:
        print(f"({len(excuse)} characters)", file=sys.stderr)


if __name__ == "__main__":
    main()
