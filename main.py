#!/usr/bin/env python3
"""Write the adulthood review entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os
import sys
from pathlib import Path


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        fail(f"source file not found: {source}")
    text = source.read_text(encoding="utf-8")
    line = text.strip()
    if not line:
        fail("entry is empty")
    if "\n" in line or "\r" in line:
        fail("entry must be a single line")
    if not 1 <= len(line) <= 160:
        fail(f"entry must be 1-160 characters (got {len(line)})")
    words = line.split()
    if len(words) > 25:
        fail(f"entry must be at most 25 words (got {len(words)})")
    if "  " in line:
        fail("entry must use single spaces between words")
    # One sentence: exactly one terminal sentence-ending mark at the end.
    if line.count(".") + line.count("!") + line.count("?") != 1:
        fail("entry must be one sentence")
    if line[-1] not in ".!?":
        fail("entry sentence must end with ., ! or ?")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
