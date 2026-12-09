#!/usr/bin/env python3
"""Validate small JSON, CSV and XML sample files using only the Python standard library."""

import argparse
import csv
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def validate_file(filepath: str) -> tuple[bool, str]:
    path = Path(filepath)
    if not path.is_file():
        return False, f"File not found: {path}"

    suffix = path.suffix.lower()
    try:
        if suffix == ".json":
            with path.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
            return True, f"Valid JSON ({type(data).__name__}) — {path}"

        if suffix == ".csv":
            with path.open("r", encoding="utf-8-sig", newline="") as handle:
                reader = csv.reader(handle)
                rows = list(reader)
            if not rows:
                return False, f"CSV is empty — {path}"
            header_width = len(rows[0])
            inconsistent = [
                number for number, row in enumerate(rows[1:], start=2)
                if len(row) != header_width
            ]
            if inconsistent:
                return False, (
                    f"CSV has {len(rows) - 1} data rows; inconsistent column "
                    f"count on line(s): {', '.join(map(str, inconsistent))} — {path}"
                )
            return True, (
                f"Valid CSV — {len(rows) - 1} data rows, "
                f"{header_width} columns — {path}"
            )

        if suffix == ".xml":
            ET.parse(path)
            return True, f"Valid XML — {path}"

        return False, (
            f"Unsupported extension '{suffix}'. Supported: .json, .csv, .xml — {path}"
        )

    except (UnicodeDecodeError, json.JSONDecodeError, csv.Error, ET.ParseError) as exc:
        return False, f"Validation failed — {path}: {exc}"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate JSON, CSV or XML sample files."
    )
    parser.add_argument("files", nargs="+", help="One or more sample file paths")
    args = parser.parse_args()

    failed = False
    for filename in args.files:
        ok, message = validate_file(filename)
        print(("PASS: " if ok else "FAIL: ") + message)
        failed = failed or not ok

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
