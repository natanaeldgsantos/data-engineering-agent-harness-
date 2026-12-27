import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/git_policy.py"
spec = importlib.util.spec_from_file_location("git_policy", SCRIPT)
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)


def test_gitflow_branch_names():
    assert all(
        policy.valid_branch(branch)
        for branch in (
            "main",
            "develop",
            "feature/add-profile",
            "bugfix/fix-dry-run",
            "release/v1.0.0",
            "hotfix/v1.0.1",
            "support/python-3.11",
        )
    )
    assert not any(
        policy.valid_branch(branch)
        for branch in (
            "work",
            "Feature/upper",
            "feature/../main",
            "feature/",
        )
    )


def test_gitflow_pull_request_targets():
    assert policy.valid_pr("feature/add-hooks", "develop")
    assert policy.valid_pr("release/v1.0.0", "main")
    assert policy.valid_pr("hotfix/v1.0.1", "main")
    assert policy.valid_pr("main", "develop")
    assert not policy.valid_pr("feature/add-hooks", "main")
    assert not policy.valid_pr("release/v1.0.0", "develop")
    assert not policy.valid_pr("develop", "main")
