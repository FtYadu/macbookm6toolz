"""Summarise the current checkout without fetching, staging or committing."""
import subprocess
import sys

for args in (["status", "--short", "--branch"], ["diff", "--check"],
             ["diff", "--cached", "--check"]):
    result = subprocess.run(["git", "--no-optional-locks", *args])
    if result.returncode:
        sys.exit(result.returncode)
