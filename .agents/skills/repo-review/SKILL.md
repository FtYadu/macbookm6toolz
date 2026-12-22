---
name: repo-review
description: Review code changes, run targeted checks and prepare a Git handoff.
---

# Repo Review

1. Identify the target checkout and requested behaviour. From that checkout use `python3 /absolute/path/to/hub.py run git-report` and read relevant diffs including staged changes. Preserve unrelated work.

2. Reproduce one failing case or describe the missing coverage. Trace inputs, file writes, network calls and error handling. Keep changes scoped.

3. For this hub run `python3 hub.py check` and `python3 -m unittest discover -s tests -v`. For other projects inspect their test instructions first.

4. Report findings by severity with paths, observed impact, tested commands and untested platforms. Distinguish local changes from published commits.
