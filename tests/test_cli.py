from deah.cli import bootstrap


def test_dry_run(tmp_path):
    plan = bootstrap(tmp_path, "aws-glue")
    assert [p for _, p in plan] == [
        "AGENTS.md",
        "harness.yaml",
        "pyproject.toml",
        "skills/pipeline-testing.md",
    ]
    assert list(tmp_path.iterdir()) == []


def test_apply_is_idempotent_and_preserves(tmp_path):
    first = bootstrap(tmp_path, "aws-glue", apply=True)
    (tmp_path / "AGENTS.md").write_text("custom", encoding="utf-8")
    second = bootstrap(tmp_path, "aws-glue", apply=True)
    assert all(action == "CREATE" for action, _ in first)
    assert all(action == "KEEP" for action, _ in second)
    assert (tmp_path / "AGENTS.md").read_text(encoding="utf-8") == "custom"
