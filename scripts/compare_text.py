#!/usr/bin/env python3
"""Show a unified diff between two UTF-8 text files."""

import argparse
import difflib
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare two UTF-8 text files and print their differences."
    )
    parser.add_argument("before", help="Original text file")
    parser.add_argument("after", help="Updated text file")
    args = parser.parse_args()

    before_path = Path(args.before)
    after_path = Path(args.after)
    for path in (before_path, after_path):
        if not path.is_file():
            parser.error(f"File not found: {path}")

    before = before_path.read_text(encoding="utf-8").splitlines(keepends=True)
    after = after_path.read_text(encoding="utf-8").splitlines(keepends=True)

    diff = difflib.unified_diff(
        before,
        after,
        fromfile=str(before_path),
        tofile=str(after_path),
    )
    output = "".join(diff)
    print(output if output else "No differences found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
