# Data Engineering Agent Harness

Bootstrap repeatable AI-agent conventions into data engineering projects.

## Quick start

```powershell
uv sync
uv run deah init ../my-project --profile aws-glue
uv run deah init ../my-project --profile aws-glue --apply
```

The initial profiles are `base`, `python`, and `aws-glue`. The default is a dry run. Existing files are preserved. The first release creates project guidance and a manifest. Hooks, MCP installation, and workflow execution are planned after profile validation.

## Development

```powershell
uv run pytest
```

## Continuous integration

GitHub Actions runs on every push to main, every pull request, and manual dispatch. The quality job covers Ubuntu and Windows with Python 3.11 and 3.13. It installs from the lockfile, checks Ruff formatting and lint, runs pytest, and builds the package. Pull requests must pass all matrix jobs before they are considered ready to merge.

## Gitflow

Use `main` for releases and `develop` for integration. Create work from `develop` using `feature/<name>` or `bugfix/<name>`, then open a pull request into `develop`. Use `release/vX.Y.Z` and `hotfix/vX.Y.Z` for pull requests into `main`. Merge release and hotfix changes back into `develop` with a follow-up pull request.

Install local hooks once per clone:

```powershell
uv sync --locked
uv run python scripts/install_hooks.py
```

The pre-commit hook checks branch naming, staged whitespace, formatting, lint and tests. The commit-msg hook requires Conventional Commits. The pre-push hook checks pushed branch names, repeats quality checks and builds the package. GitHub Actions enforces branch naming and PR source/target rules, then runs the quality matrix. Configure GitHub branch protection to require the Gitflow policy and all quality matrix checks before merging.
