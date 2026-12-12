# Quality helper scripts

- `check_coverage.py` enforces a minimum line-coverage percentage from Cobertura XML or LCOV.
- `audit_junit.py` summarises JUnit XML and detects common flaky-test markers.

Run the helper tests with:

```sh
python3 -m unittest discover -s scripts/quality -p 'test_*.py'
```

These scripts use only the Python standard library. They intentionally do not install or select a project's test runner.
