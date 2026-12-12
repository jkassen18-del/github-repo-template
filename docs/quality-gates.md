# Quality Gates and Test Reliability

The template stays language-agnostic. It provides reusable workflow building blocks; each consuming repository supplies commands that match its manifests, lockfiles and local developer workflow.

## Reusable quality workflow

Call `.github/workflows/reusable-quality-gates.yml` from a project workflow and provide:

- `setup-command`: deterministic dependency installation from the committed lockfile.
- `lint-command` and `typecheck-command`: static quality checks.
- `test-command`: unit tests.
- `integration-test-command` and `e2e-test-command`: optional integration and end-to-end suites.
- `build-command`: production build or package.
- `coverage-file` and `coverage-threshold`: optional Cobertura XML or LCOV line coverage gate.
- `junit-report-glob`: optional JUnit XML reports for test-result auditing.

Example caller (replace commands and report paths with those verified in your project):

```yaml
name: Project CI
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  quality:
    uses: ./.github/workflows/reusable-quality-gates.yml
    with:
      setup-command: npm ci
      lint-command: npm run lint
      typecheck-command: npm run typecheck
      test-command: npm run test:unit -- --ci
      integration-test-command: npm run test:integration
      e2e-test-command: npm run test:e2e
      build-command: npm run build
      coverage-file: coverage/cobertura-coverage.xml
      coverage-threshold: 80
      junit-report-glob: test-results/**/*.xml
```

Do not copy this example blindly. Remove commands your project does not have and ensure the test runner emits the selected report format. Keep test credentials out of untrusted pull-request workflows.

## Coverage policy

- Start with a baseline measured on the default branch.
- Set a realistic threshold and raise it gradually.
- Prefer changed-code coverage when supported by the test platform.
- Do not lower a threshold merely to make a failing build green.
- The included checker supports Cobertura XML and LCOV line coverage.

## Mutation testing

Mutation testing checks whether tests detect deliberately introduced defects. Use the reusable mutation workflow on critical modules or a scheduled subset rather than running an expensive full mutation suite on every pull request.

Examples of framework-specific commands:

- JavaScript/TypeScript: Stryker.
- Python: mutmut or cosmic-ray.
- Java/Kotlin: PIT.
- Rust: cargo-mutants.

Choose a mutation score threshold only after measuring a trustworthy baseline. Exclude generated code and code that cannot meaningfully be mutated, and retain mutation reports as CI artifacts in the caller workflow.

## Flaky-test controls

A flaky test passes and fails without a relevant code change. Retries can help identify intermittent failures but must not hide them.

1. Record retries and preserve the first failure.
2. Track each quarantined test with an owner, issue and expiry date.
3. Keep quarantined tests visible in reporting; never silently skip them.
4. Re-run suspected flakes in isolation and under load to identify shared state, timing, ordering or external-service dependencies.
5. Remove quarantine once fixed; expire stale entries automatically.

The reusable JUnit audit detects common `flakyFailure` / `flakyError` elements and properties whose names contain `flaky`. It cannot infer intermittency from a single ordinary JUnit report; configure your test runner to emit retry/flaky markers or run a dedicated repeat-test job.
