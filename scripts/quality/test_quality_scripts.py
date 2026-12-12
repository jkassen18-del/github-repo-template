#!/usr/bin/env python3
"""Unit tests for the portable quality-gate report parsers."""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_coverage", ROOT / "check_coverage.py")
coverage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(coverage)


class CoverageTests(unittest.TestCase):
    def test_cobertura_percentage(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "coverage.xml"
            report.write_text('<coverage line-rate="0.875"/>', encoding="utf-8")
            self.assertAlmostEqual(coverage.cobertura_percent(report), 87.5)

    def test_lcov_percentage(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "lcov.info"
            report.write_text("SF:a.py\nLF:8\nLH:6\nend_of_record\n", encoding="utf-8")
            self.assertAlmostEqual(coverage.lcov_percent(report), 75.0)

    def test_lcov_rejects_empty_report(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "lcov.info"
            report.write_text("SF:a.py\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                coverage.lcov_percent(report)

    def test_junit_audit_accepts_clean_report(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "junit.xml"
            report.write_text('<testsuite tests="1" failures="0" errors="0"><testcase name="ok"/></testsuite>', encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "audit_junit.py"), "--report-glob", str(report), "--fail-on-flaky"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_junit_audit_fails_on_flaky_marker(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "junit.xml"
            report.write_text('<testsuite tests="1"><testcase name="sometimes"><flakyFailure/></testcase></testsuite>', encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "audit_junit.py"), "--report-glob", str(report), "--fail-on-flaky"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 1)


if __name__ == "__main__":
    unittest.main()
