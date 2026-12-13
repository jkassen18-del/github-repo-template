#!/usr/bin/env python3
"""Summarise JUnit XML reports and detect common flaky-test markers."""
from __future__ import annotations

import argparse
import glob
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report-glob", required=True)
    parser.add_argument("--fail-on-flaky", action="store_true")
    args = parser.parse_args()
    paths = sorted({Path(p) for p in glob.glob(args.report_glob, recursive=True) if Path(p).is_file()})
    if not paths:
        print(f"No JUnit reports matched: {args.report_glob}", file=sys.stderr)
        return 2

    suites = tests = failures = errors = skipped = flaky = 0
    for path in paths:
        try:
            root = ET.parse(path).getroot()
        except (ET.ParseError, OSError) as exc:
            print(f"Invalid JUnit report {path}: {exc}", file=sys.stderr)
            return 2
        nodes = [root] if root.tag.endswith("testsuite") else list(root.iter())
        for node in nodes:
            if not node.tag.endswith("testsuite"):
                continue
            suites += 1
            tests += int(node.attrib.get("tests", "0"))
            failures += int(node.attrib.get("failures", "0"))
            errors += int(node.attrib.get("errors", "0"))
            skipped += int(node.attrib.get("skipped", "0"))
        flaky += sum(1 for node in root.iter() if node.tag.endswith(("flakyFailure", "flakyError")))
        for prop in root.iter():
            if prop.tag.endswith("property") and "flaky" in prop.attrib.get("name", "").lower():
                value = prop.attrib.get("value", "true").lower()
                if value not in {"", "0", "false", "no"}:
                    flaky += 1

    print(f"JUnit reports: {len(paths)}; suites: {suites}; tests: {tests}; failures: {failures}; errors: {errors}; skipped: {skipped}; flaky markers: {flaky}")
    if failures or errors:
        print("JUnit reports contain failing tests.", file=sys.stderr)
        return 1
    if args.fail_on_flaky and flaky:
        print("Flaky-test markers found; investigate and remove/quarantine with an owner and expiry.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
