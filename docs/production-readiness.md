# Production Readiness Checklist

Use this checklist when creating a repository from the template. Mark items not applicable with a reason; do not treat a checked box as evidence unless the configuration or run can be inspected.

## Repository governance

- [ ] Protect the default branch with a ruleset.
- [ ] Require pull requests, appropriate reviews and required status checks.
- [ ] Add real maintainers to `.github/CODEOWNERS`.
- [ ] Enable Dependabot alerts, security updates and dependency graph.
- [ ] Enable secret scanning and push protection where supported.
- [ ] Configure private vulnerability reporting where supported.
- [ ] Set Actions default token permissions to read-only.
- [ ] Restrict allowed Actions and pin third-party actions to verified full SHAs.

## Engineering quality

- [ ] Add project-specific format, lint, type-check, test and build commands.
- [ ] Establish coverage baseline and enforce a justified threshold.
- [ ] Add integration and end-to-end coverage for critical user journeys.
- [ ] Configure JUnit or another machine-readable test report.
- [ ] Track flaky tests with owners and expiry dates.
- [ ] Add mutation testing for high-risk business logic.
- [ ] Define performance budgets and load-test critical paths.

## Security and supply chain

- [ ] Confirm CodeQL supports and detects the project's languages.
- [ ] Run secret scanning and remediate exposed credentials by rotation, not merely deletion.
- [ ] Review dependency changes and vulnerable transitive packages.
- [ ] Scan containers, infrastructure-as-code and built artifacts where used.
- [ ] Generate an SBOM for the release artifact.
- [ ] Verify build provenance and artifact digests.
- [ ] Threat-model authentication, authorisation, data flows and external integrations.

## Release and operations

- [ ] Choose a versioning and changelog policy.
- [ ] Produce immutable release artifacts and checksums.
- [ ] Promote the same artifact through staging and production.
- [ ] Protect production with an approval environment.
- [ ] Configure OIDC or narrowly scoped deployment credentials.
- [ ] Add health checks, smoke tests, monitoring and alert ownership.
- [ ] Document rollback and database migration recovery.
- [ ] Create an operational runbook and incident communication plan.

## Evidence

For each critical control, record the workflow, ruleset, scan result, test report, runbook or owner that proves it is active. A workflow file existing in the repository does not mean the corresponding GitHub account setting is enabled.
