"""Macbook M6 Toolz. Python 3.10+, no required pip dependencies."""
import argparse
import json
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
DOCS = {"skill": ".agents/skills/*/SKILL.md", "knowledge": "knowledge/*.md",
        "workflow": "workflows/*.md", "template": "templates/*.md",
        "plugin": "plugins/*/plugin.json"}


def public_file(path):
    if path.resolve() != path or not path.is_file() or path.stat().st_size > 256_000:
        raise ValueError(f"Expected a small regular file with no symlinks: {path}")
    return path.read_text(encoding="utf-8")


def catalog(root=ROOT):
    records = {}
    tools = set()
    for kind, pattern in DOCS.items():
        for path in sorted(root.glob(pattern)):
            slug = path.parent.name if kind in ("skill", "plugin") else path.stem
            if not SLUG.fullmatch(slug) or len(slug) > 64:
                raise ValueError(f"Invalid identifier at {path}")
            body = public_file(path)
            key = f"{kind}/{slug}"
            if kind == "plugin":
                data = json.loads(body)
                if not isinstance(data, dict) or data.get("name") != slug:
                    raise ValueError(f"Check plugin name in {path}")
                summary = data.get("description")
                commands = data.get("tools")
                if not isinstance(commands, dict) or not commands:
                    raise ValueError(f"No tools in {key}")
                for name, help_text in commands.items():
                    if (not SLUG.fullmatch(name) or name in tools
                            or not isinstance(help_text, str) or not help_text.strip()):
                        raise ValueError(f"Invalid or repeated tool in {key}: {name}")
                    tools.add(name)
                    script = root / "tools" / (name + ".py")
                    compile(public_file(script), str(script), "exec")
                    records["tool/" + name] = (help_text, script)
            elif kind == "skill":
                meta = re.match(r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", body)
                if not meta or meta[1] != slug or not body[meta.end():].strip():
                    raise ValueError(f"Check skill header and instructions in {path}")
                summary = meta[2]
            else:
                summary = body.split("\n")[0].removeprefix("# ") if body.startswith("# ") else None
            if not isinstance(summary, str) or not summary.strip():
                raise ValueError(f"Missing summary in {key}")
            records[key] = (summary, path)
    return records


def search(records, query=""):
    terms = query.lower().split()
    return [{"id": key, "description": desc, "path": str(path.relative_to(ROOT))}
            for key, (desc, path) in records.items()
            if all(term in (key + " " + desc).lower() for term in terms)]


def doctor():
    result = {"os": platform.system(), "arch": platform.machine(),
              "python": platform.python_version(),
              "free_disk_gib": round(shutil.disk_usage(ROOT).free / 2**30, 1),
              "optional": {cmd: bool(shutil.which(cmd)) for cmd in
                           ("brew", "ffprobe", "ffmpeg", "ollama", "codex", "claude")}}
    if platform.system() == "Darwin":
        result["macOS"] = platform.mac_ver()[0]
        for label, field in (("chip", "machdep.cpu.brand_string"), ("memory_gib", "hw.memsize")):
            read = subprocess.run(["/usr/sbin/sysctl", "-n", field], capture_output=True,
                                  text=True, timeout=5, check=False)
            value = read.stdout.strip()
            if read.returncode == 0:
                result[label] = round(int(value) / 2**30, 1) if value.isdigit() else value
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="cmd", required=True)
    commands.add_parser("doctor", help="Check this computer without changing it")
    commands.add_parser("check", help="Validate skills, plugin manifests and tool syntax")
    listing = commands.add_parser("list", help="Search names and descriptions")
    listing.add_argument("query", nargs="?", default="")
    listing.add_argument("--json", action="store_true")
    commands.add_parser("show", help="Read a catalog entry").add_argument("id")
    run = commands.add_parser("run", help="Run a reviewed local Python tool")
    run.add_argument("name")
    run.add_argument("args", nargs=argparse.REMAINDER)
    args = cli.parse_args()
    if args.cmd == "doctor":
        print(json.dumps(doctor(), indent=2))
        return 0
    records = catalog()
    if args.cmd == "check":
        for kind in (*DOCS, "tool"):
            count = sum(k.startswith(kind + "/") for k in records)
            if not count:
                cli.error(f"No {kind} entries found")
            print(f"{kind}: {count}")
        scripts = {p.stem for p in (ROOT / "tools").glob("*.py")}
        missing = sorted(s for s in scripts if "tool/" + s not in records)
        if missing:
            cli.error(f"Unregistered tools: {missing}")
    elif args.cmd == "list":
        rows = search(records, args.query)
        if args.json:
            print(json.dumps(rows, indent=2))
        else:
            for row in rows:
                print(f"{row['id']:32} {row['description']}")
    elif args.cmd == "show":
        if args.id not in records:
            cli.error("Unknown entry. Use list to see available IDs.")
        print(public_file(records[args.id][1]), end="")
    else:
        key = "tool/" + args.name
        if key not in records:
            cli.error("Unknown tool. Use list tool/ to see available tools.")
        return subprocess.call([sys.executable, "-I", str(records[key][1]), *args.args])
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, SyntaxError, subprocess.SubprocessError) as exc:
        sys.exit(f"hub: {exc}")
