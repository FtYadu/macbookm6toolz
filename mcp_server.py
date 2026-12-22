"""Read-only stdio adapter. Expose only public guide files from one committed snapshot."""
import re
import subprocess

from mcp.server.fastmcp import FastMCP

from hub import ROOT, SLUG

server = FastMCP("Macbook M6 Toolz")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8")


def snapshot():
    rev = git("rev-parse", "--verify", "HEAD").strip()
    docs = {}
    slug = SLUG.pattern
    for path in git("ls-tree", "-r", "--name-only", rev, "--",
                    ".agents/skills", "knowledge", "workflows", "templates").splitlines():
        if not re.fullmatch(rf"(?:\.agents/skills/{slug}/SKILL|(?:knowledge|workflows|templates)/{slug})\.md", path):
            continue
        spec = f"{rev}:{path}"
        if int(git("cat-file", "-s", spec)) <= 256_000:
            docs[path] = git("show", spec)
    return docs


DOCS = snapshot()


@server.tool()
def find_guides(query: str = "") -> list[str]:
    """Search public guide names and Markdown for all words. Empty query lists guides."""
    terms = query.casefold().split()
    return [path for path, body in DOCS.items()
            if all(term in (path + " " + body).casefold() for term in terms)]


@server.tool()
def read_guide(path: str) -> str:
    """Read one exact guide path returned by find_guides."""
    if path not in DOCS:
        raise ValueError("Unknown guide")
    return DOCS[path]


if __name__ == "__main__":
    server.run(transport="stdio")
