"""The One-Line Excuse-Off entry.

Writes one excuse, at most 180 characters, for breaking something in
production to /output/entry.txt (override with MAKEFUN_OUTPUT_DIR).
"""

import os
import sys

LINE = (
    "I did not delete the users table. I archived it aggressively, "
    "and the backup was archived even more aggressively."
)


def validate_line(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line must not be empty or whitespace only")
    if len(line) > 180:
        raise ValueError(f"line is {len(line)} chars, over the 180-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> int:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Re-read verification: confirm what landed on disk is exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content differs from LINE"
    validate_line(written)
    print(f"Wrote {path}: {len(LINE)} chars, valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
