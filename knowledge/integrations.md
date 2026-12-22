# Agent clients and local integration boundaries

## In this checkout

- [Codex](https://developers.openai.com/codex/skills/) reads project skills from `.agents/skills/`. Open the checkout as the workspace. Try `$media-preflight`.
- [Claude Code](https://code.claude.com/docs/en/skills) uses the project link `.claude/skills` to the same directory. Try `/media-preflight`. Clone with Git to preserve links. If symlinks are unavailable, read the canonical file directly.
- Other agents can read AGENTS.md and use `python3 hub.py list --json`. Run commands from the repo root unless the tool needs a different working directory.
- For a different project, use the absolute path to hub.py or the read-only MCP bridge. No global skill directory or client configuration is modified by cloning.

## Optional read-only MCP server

Use Python 3.10+ and Git. From the repository root, create a dedicated environment and run the optional integration test.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-mcp.txt
.venv/bin/python -m unittest discover -s tests -p 'test_mcp.py' -v
pwd
```

For clients using JSON with mcpServers, merge the entry in [examples/mcp.json](../examples/mcp.json) into your existing local configuration. Replace both path prefixes with the absolute path returned by pwd. For other clients use the same interpreter as the stdio command and the server script as its sole argument. Reconnect and call find_guides with query `campaign`, then read_guide with a returned path.

The [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) adapter indexes the Git HEAD snapshot at startup. It includes committed SKILL.md files and top-level Markdown guides in knowledge, workflows and templates matching the hub naming convention. It exposes no shell, arbitrary path reader, model call or write tool. Restart after updating. A local commit is visible even before pushing, so keep sensitive content out of these paths.

## Extending the catalog

1. Add `.agents/skills/my-skill/SKILL.md` with the same two single-line fields and order as an existing skill. Match the name to the lowercase folder slug. Use a plain description without YAML punctuation such as a colon followed by a space. Give a trigger, inputs, procedure and verification.
2. Add guides as `knowledge/my-topic.md`, `workflows/my-flow.md` or `templates/my-form.md` starting with an H1. Keep each catalog file under 256 KB.
3. For CLI plugins, copy a manifest into `plugins/my-pack/plugin.json`. Set name to my-pack and map unique tool names to help text in tools. Each tool maps to `tools/NAME.py`. Scripts receive arguments directly via Python isolated mode. They run with your user privileges. Review code and dependencies before running. These manifests are specific to this hub.
4. Add synthetic tests, run the checks in the README and review the staged diff. No index regeneration is needed.
