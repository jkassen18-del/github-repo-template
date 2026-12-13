# Releases, SBOMs and Provenance

## Automated release pull requests

The `.github/workflows/release-please.yml` workflow uses Conventional Commits to open or update a release pull request on pushes to `main`. Review the proposed version, changelog and breaking-change notes before merging it. Merging the release PR creates the version tag and GitHub Release.

The included `simple` release type is language-agnostic. If the project uses a package-specific version file or release strategy, configure Release Please for that ecosystem instead. Do not manually edit generated release notes without understanding the next release calculation.

## Source SBOM

The supply-chain workflow generates an SPDX JSON SBOM for the repository source and uploads it as a short-lived Actions artifact. This is a useful baseline for the template itself; it is not a substitute for an SBOM generated from the final packaged application or container image.

For application repositories, generate an SBOM from the exact release artifact or image digest and publish it alongside that artifact.

## Provenance

The workflow attests the generated SBOM using GitHub artifact attestations. For a deployable application, also attest the exact binary, package or container image that is promoted between environments. Verify attestations before deployment or distribution.

## Release checklist

- Required CI and security checks passed on the release commit.
- Version and changelog match the project's release policy.
- Release artifacts are immutable and have recorded checksums.
- SBOM corresponds to the released artifact, not merely the source checkout.
- Provenance attestation verifies against the expected repository and workflow identity.
- No credentials or environment-specific configuration are embedded in artifacts.
- Rollback or roll-forward instructions are available.

## Permissions and setup

The release workflow requires `contents: write` and `pull-requests: write`. The supply-chain workflow requires OIDC and attestation permissions. Review repository Actions policies and plan support before enabling these workflows. Do not grant write permissions globally.

## Publishing release assets

The reusable `.github/workflows/reusable-release-artifacts.yml` workflow can build project-specific release files, verify that the configured glob matches files, generate SHA-256 checksum sidecars and upload both files to the GitHub Release. Call it from a project workflow triggered by `release: published`; supply the actual build command and artifact path. Do not assume a universal output directory or package format.

The reusable workflow needs `contents: write` for the publishing job. The default `GITHUB_TOKEN` is used unless a narrowly scoped `RELEASE_TOKEN` is explicitly passed. Prefer the default token.
