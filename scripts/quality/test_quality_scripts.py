#!/usr/bin/env python3
"""Unit tests for the portable quality-gate report parsers."""
import importlib.util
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


if __name__ == "__main__":
    unittest.main()
