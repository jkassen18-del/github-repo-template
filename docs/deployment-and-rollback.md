# Deployment and Rollback Playbook

The template does not deploy by default because it cannot know the target cloud, artifact format, credentials or production topology. Add a provider-specific workflow only after these details are documented.

## Promotion model

1. Build once from a reviewed commit.
2. Record the immutable artifact digest and attach test, scan, SBOM and provenance evidence.
3. Deploy that exact artifact to staging.
4. Run smoke tests, health checks and (where relevant) migration verification.
5. Require approval through a protected production GitHub Environment.
6. Promote the same digest to production; do not rebuild it.
7. Verify service health and record the deployment URL, commit, artifact digest and environment.

## Credential model

Prefer workload identity federation / OIDC over long-lived cloud access keys. Grant permissions to the deployment job only. Store unavoidable secrets in the appropriate GitHub Environment, not in repository files or workflow logs.

## Rollback decision

Define rollback triggers before release, such as elevated error rate, failed critical user journeys, data-integrity alerts or sustained SLO violations. A rollback plan must state:

- Who can initiate it and who must be notified.
- The last known-good artifact digest and how to redeploy it.
- Whether database changes are backward-compatible.
- How to handle queued jobs, caches, feature flags and external side effects.
- How to verify recovery and preserve incident evidence.

Database rollback is not always safe. Prefer expand/contract migrations and a documented roll-forward path for irreversible schema or data changes.

## Post-deployment verification

Run provider-specific health checks and application smoke tests. Confirm key dependencies, authentication, background workers and critical user journeys. If verification fails, stop further promotion and follow the rollback/roll-forward decision tree.

## Concurrency

Serialize deployments per environment. Do not cancel an in-progress production deployment merely because a newer commit arrived. Cancel superseded pre-deployment CI checks instead.

## Reusable protected deployment workflow

The `.github/workflows/reusable-deployment.yml` workflow binds a deployment job to a named GitHub Environment, serializes deployments for that environment, runs the provider-specific deployment command and then runs a required health-check command. Configure environment protection rules and required reviewers in repository settings; the workflow file alone does not create approvals.

Example caller:

```yaml
name: Deploy staging
on:
  workflow_dispatch:
permissions:
  contents: read
  id-token: write
jobs:
  deploy:
    uses: ./.github/workflows/reusable-deployment.yml
    with:
      environment: staging
      deploy-command: ./scripts/deploy.sh staging
      health-check-command: ./scripts/health-check.sh https://staging.example.invalid/health
```

Replace example commands with reviewed scripts that deploy the already-built immutable artifact. Configure OIDC trust in the cloud provider and grant the minimum required permissions. A production caller should use `environment: production` and the protected production Environment.
