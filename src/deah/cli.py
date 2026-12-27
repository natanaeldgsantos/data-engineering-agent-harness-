import argparse
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
PROFILES = ROOT / "profiles"


def profile(name):
    path = PROFILES / name / "profile.yaml"
    if not path.is_file():
        raise ValueError(f"Unknown profile: {name}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    files = {}
    if data.get("extends"):
        files.update(profile(data["extends"]))
    files.update(
        {target: ROOT / source for target, source in data.get("files", {}).items()}
    )
    return files


def bootstrap(target, name, apply=False):
    target = target.resolve()
    files = profile(name)
    plan = []
    for relative, source in files.items():
        destination = target / relative
        if destination.exists():
            plan.append(("KEEP", relative))
        else:
            plan.append(("CREATE", relative))
            if apply:
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, destination)
    return plan


def main():
    parser = argparse.ArgumentParser(prog="deah")
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init")
    init.add_argument("path", type=Path)
    init.add_argument(
        "--profile", default="base", choices=["base", "python", "aws-glue"]
    )
    init.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        for action, path in bootstrap(args.path, args.profile, args.apply):
            print(f"{action:6} {path}")
        if not args.apply:
            print("Dry run. Add --apply to create missing files.")
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(2)
