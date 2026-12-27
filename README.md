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
