# Security Automation

The template includes several low-cost, language-agnostic security checks. Review their output and configure repository settings; a workflow cannot enable account-level GitHub security features.

## Included workflows

| Workflow | Purpose | Trigger |
|---|---|---|
| `codeql.yml` | Static code analysis for CodeQL-supported languages | Pull requests, main, weekly schedule |
| `secret-scan.yml` | Gitleaks secret detection across repository history | Pull requests, main, weekly schedule |
| `filesystem-security.yml` | Trivy dependency vulnerability and IaC misconfiguration scan | Pull requests, main, weekly schedule |
| `dependency-review.yml` | Review dependency changes introduced by a pull request | Pull requests to main |
| `supply-chain.yml` | Generate SPDX source SBOM and attest its provenance | Main, published releases |

## Required repository settings

After creating a repository from the template:

1. Enable the dependency graph, Dependabot alerts and security updates where available.
2. Enable secret scanning and push protection where available on the account plan.
3. Enable private vulnerability reporting if appropriate.
4. Set Actions default token permissions to read-only.
5. Review the allowed-actions policy and pin third-party actions to verified full commit SHAs for higher-assurance repositories.
6. Configure security alert ownership and a remediation SLA.

## Triage

- Rotate any credential that may have been exposed. Deleting it from the latest commit is not sufficient.
- Confirm whether a dependency finding is reachable and exploitable, but do not dismiss a finding solely because exploitation is not immediately obvious.
- Fix exploitable high/critical findings before release or document a time-bounded exception with an owner.
- Treat SARIF uploads and security dashboards as evidence, not as proof that every language or configuration is covered.

## Scope and limitations

CodeQL only analyses supported languages and may need a project-specific build configuration for compiled applications. Trivy filesystem scanning is not a substitute for scanning a built container image. The supplied SBOM describes the repository source tree; application projects should generate an SBOM for the exact package or image that is released. GitHub secret scanning, push protection, Dependabot alerts and private reporting require repository/account settings and may depend on plan or visibility.
