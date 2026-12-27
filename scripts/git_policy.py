"""Validate Gitflow branch, pull request and commit naming."""

import argparse
import re
import sys
from pathlib import Path

BRANCH = re.compile(
    r"^(main|develop|feature/[a-z0-9][a-z0-9._/-]*|bugfix/[a-z0-9][a-z0-9._/-]*|release/v?[0-9][a-zA-Z0-9.+-]*|hotfix/v?[0-9][a-zA-Z0-9.+-]*|support/[a-z0-9][a-z0-9._/-]*)$"
)
MESSAGE = re.compile(
    r"^(feat|fix|docs|style|refactor|test|build|ci|chore|perf)(\([a-z0-9._/-]+\))?: .{3,}$"
)


def valid_branch(branch):
    return (
        bool(BRANCH.fullmatch(branch))
        and ".." not in branch
        and not branch.endswith(("/", "."))
    )


def valid_pr(head, base):
    if base == "develop":
        return head.startswith(("feature/", "bugfix/")) or head == "main"
    if base == "main":
        return head.startswith(("release/", "hotfix/"))
    return False


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="check", required=True)
    branch = sub.add_parser("branch")
    branch.add_argument("name")
    pr = sub.add_parser("pr")
    pr.add_argument("head")
    pr.add_argument("base")
    commit = sub.add_parser("commit")
    commit.add_argument("message_file")
    args = parser.parse_args()
    if args.check == "branch":
        ok = valid_branch(args.name)
        detail = f"invalid Gitflow branch: {args.name}"
    elif args.check == "pr":
        ok = valid_pr(args.head, args.base)
        detail = f"PR {args.head} -> {args.base} does not follow Gitflow"
    else:
        message = Path(args.message_file).read_text(encoding="utf-8").splitlines()[0]
        ok = bool(MESSAGE.fullmatch(message))
        detail = "commit message must follow Conventional Commits"
    if not ok:
        print(detail, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
