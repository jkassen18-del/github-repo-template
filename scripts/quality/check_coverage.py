#!/usr/bin/env python3
"""Check line coverage from Cobertura XML or LCOV using only the Python standard library."""
from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def cobertura_percent(path: Path) -> float:
    root = ET.parse(path).getroot()
    rate = root.attrib.get("line-rate")
    if rate is None:
        raise ValueError("Cobertura report is missing the line-rate attribute")
    return float(rate) * 100.0


def lcov_percent(path: Path) -> float:
    found = hit = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("LF:"):
            found += int(line[3:])
        elif line.startswith("LH:"):
            hit += int(line[3:])
    if found == 0:
        raise ValueError("LCOV report contains no LF line records")
    return hit / found * 100.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--minimum", required=True, type=float)
    args = parser.parse_args()
    if not 0 <= args.minimum <= 100:
        parser.error("--minimum must be between 0 and 100")
    if not args.report.is_file():
        print(f"Coverage report not found: {args.report}", file=sys.stderr)
        return 2
    try:
        if args.report.suffix.lower() == ".xml":
            actual = cobertura_percent(args.report)
        elif args.report.name.lower().endswith((".info", ".lcov")):
            actual = lcov_percent(args.report)
        else:
            raise ValueError("Supported formats are Cobertura XML and LCOV (.info/.lcov)")
    except (ET.ParseError, OSError, ValueError, KeyError) as exc:
        print(f"Could not read coverage report: {exc}", file=sys.stderr)
        return 2
    print(f"Line coverage: {actual:.2f}% (minimum: {args.minimum:.2f}%)")
    if actual + 1e-9 < args.minimum:
        print("Coverage threshold not met.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
