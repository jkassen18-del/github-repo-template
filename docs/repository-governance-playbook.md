# Repository Governance Playbook

Use this after creating a new repository from the template to apply required protection settings.

## Preconditions

- GitHub CLI installed and authenticated (`gh auth status`)
- Repository admin permission
- Replace placeholders (`<owner>`, `<repo>`, `<team-slug>`, `<reviewer>`) with real values

## 1. Branch protection and required checks

Use branch rulesets in repository settings, or apply equivalent settings manually:

- Require pull request before merge
- Require at least 1 approval
- Require conversation resolution
- Require status checks:
  - `Build`
  - `Test`
  - `Pull Request Validation / Validate pull request metadata`
  - `Pull Request Validation / Validate workflow edits and placeholders`
- Block force pushes and branch deletion

If merge queue is enabled, ensure required workflows also support `merge_group`.

## 2. Actions security baseline

- Set default `GITHUB_TOKEN` permissions to read-only
- Require approval for all outside collaborator workflow runs
- Restrict allowed actions according to organization policy

## 3. Environment protection for deployment

Create deployment environments and configure each one (for example `production1`,
`production2`, `production3`):

- Required reviewers (`<team-slug>` or named users)
- Prevent self-review where your operating model allows it
- Restrict deployments to protected branches/tags
- Store deployment secrets at the environment scope

## 4. Governance labels

Create required labels used by CI policy:

- `workflow-change-approved` - required when a PR modifies `.github/workflows/*`

## 5. Verify protections

Open a test PR and confirm:

1. `Build` and `Test` run and pass on the PR.
2. PR validation jobs run and pass.
3. Editing a workflow without `workflow-change-approved` fails PR validation.
4. Workflow edit passes once the label is added.
5. Merge to `main` triggers the single `Build Test Release` workflow and creates a release.
6. Deployment run shows **Review deployments** with selectable environments and
  only approved environments proceed.

## 6. Ongoing maintenance

- Keep `AGENTS.md`, `.github/copilot-instructions.md`, and `.github/instructions/*.instructions.md` aligned.
- Keep required check names in branch protection synchronized with workflow/job names.
- Re-run template checks after governance updates:

```bash
python scripts/validate-template.py
python scripts/validate-governance-files.py
python -m unittest discover -s scripts/sharding -p 'test_*.py'
```
