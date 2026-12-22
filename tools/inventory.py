"""Read metadata only. Hidden paths and symlinks are skipped."""
import argparse
import json
import os
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("folder", type=Path)
args = parser.parse_args()
if not args.folder.is_dir() or args.folder.is_symlink():
    parser.error("Choose a real directory")
counts = {}
errors = []
for root, dirs, names in os.walk(args.folder, onerror=lambda e: errors.append(e.filename)):
    dirs[:] = [d for d in dirs if not d.startswith(".")]
    for name in names:
        file = Path(root) / name
        if name.startswith(".") or file.is_symlink():
            continue
        try:
            if not file.is_file():
                continue
            size = file.stat().st_size
        except OSError:
            errors.append(str(file))
            continue
        row = counts.setdefault(file.suffix.lower() or "(none)", {"count": 0, "bytes": 0})
        row["count"] += 1
        row["bytes"] += size
print(json.dumps({"extensions": counts, "unreadable": errors}, sort_keys=True, indent=2))
raise SystemExit(int(bool(errors)))
