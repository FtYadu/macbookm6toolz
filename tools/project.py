"""Plan a shoot directory under an existing parent. Never merge with an existing project."""
import argparse
import json
import re
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("name")
parser.add_argument("--parent", type=Path, default=Path.cwd())
parser.add_argument("--apply", action="store_true")
args = parser.parse_args()
if not re.fullmatch("[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}", args.name):
    parser.error("Use letters, digits, dashes and underscores")
if not args.parent.is_dir():
    parser.error("Parent must already exist")
target = args.parent.resolve() / args.name
if target.exists() or target.is_symlink():
    parser.error("Project already exists")
folders = ["01_brief", "02_originals", "03_audio", "04_proxies", "05_edit",
           "06_graphics", "07_review", "08_delivery"]
if args.apply:
    try:
        target.mkdir()
        for folder in folders:
            (target / folder).mkdir()
    except OSError as exc:
        parser.error(f"Creation interrupted. Check {target} for partial results. {exc}")
print(json.dumps({"created": args.apply, "project": str(target), "folders": folders}, indent=2))
