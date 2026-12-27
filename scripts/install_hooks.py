#!/usr/bin/env python3
"""Install repository Git hooks without replacing an existing custom path."""

import subprocess
import sys


def main():
    current = subprocess.run(
        ["git", "config", "--local", "--get", "core.hooksPath"],
        capture_output=True,
        text=True,
        check=False,
    )
    if current.returncode == 0 and current.stdout.strip() != ".githooks":
        print(f"Existing core.hooksPath: {current.stdout.strip()}", file=sys.stderr)
        return 2
    subprocess.run(
        ["git", "config", "--local", "core.hooksPath", ".githooks"], check=True
    )
    print("Installed .githooks for this repository.")


if __name__ == "__main__":
    raise SystemExit(main())
