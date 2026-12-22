# Macbook M6 Toolz

A shared workspace for AI agents on an Apple silicon Mac with 32 GB of memory. Plan a shoot, inspect footage, audit campaigns or build a small automation using the same set of reusable instructions and local tools.

**[Skills](.agents/skills) · [Tools](tools) · [Plugins](plugins) · [Knowledge](knowledge) · [Workflows](workflows) · [Client setup](knowledge/integrations.md)**

## Start on your Mac

Use Git and Python 3.10 or newer. The basic CLI needs no pip packages, model downloads or API keys. If Python is missing or too old, install a supported version from [Python for macOS](https://www.python.org/downloads/macos/).

```sh
git clone https://github.com/FtYadu/macbookm6toolz.git
cd macbookm6toolz
python3 --version
python3 hub.py doctor
python3 hub.py check
python3 hub.py list
```

Open this folder in **Codex** or **Claude Code**. Try this prompt with the included sample data.

> Use campaign-audit on examples/ads.csv. Compare Launch and Retarget, identify what the data cannot prove, then propose two 15-second reel hooks. Keep it local.

For other clients, point the agent at [AGENTS.md](AGENTS.md) or connect the optional [read-only MCP server](knowledge/integrations.md). This repo supplies skills and tools. Bring your own agent or model.

## Pick a workflow

| Goal | Guide | Skills |
| --- | --- | --- |
| Plan a shoot and check delivery | [Shoot to delivery](workflows/shoot-to-delivery.md) | [Photo brief](.agents/skills/photo-brief/SKILL.md), [reel director](.agents/skills/reel-director/SKILL.md), [shoot setup](.agents/skills/shoot-setup/SKILL.md), [media preflight](.agents/skills/media-preflight/SKILL.md) |
| Explain sales changes and test a creative | [Weekly growth](workflows/weekly-growth.md) | [Campaign audit](.agents/skills/campaign-audit/SKILL.md), [tracking links](.agents/skills/tracking-links/SKILL.md) |
| Design and review an integration | [Build automation](workflows/build-automation.md) | [Automation design](.agents/skills/automation-design/SKILL.md), [repo review](.agents/skills/repo-review/SKILL.md) |
| Run local AI alongside editing apps | [32 GB playbook](knowledge/mac-32gb.md) | [Mac check](.agents/skills/mac-check/SKILL.md), [local model](.agents/skills/local-model/SKILL.md) |
| Collect evidence and reuse lessons | [Templates](templates) | [Research brief](.agents/skills/research-brief/SKILL.md), [knowledge capture](.agents/skills/knowledge-capture/SKILL.md) |

## Run a tool directly

The **studio**, **growth** and **workstation** plugins group seven CLI tools. Use `python3 hub.py run NAME --help` for argument details on tools with options. Paths with spaces should be quoted.

```sh
# Find a skill or read the instructions
python3 hub.py list campaign
python3 hub.py show skill/reel-director

# Growth • try a synthetic report and a tracking URL
python3 hub.py run metrics examples/ads.csv
python3 hub.py run utm 'https://example.org/shop' --source instagram --medium paid_social --campaign launch

# Studio • preview only, then inspect a trusted clip if available
python3 hub.py run project Coffee_Shoot --parent "$HOME"
python3 hub.py run inventory examples
# python3 hub.py run probe "/path/to/clip.mov"

# Workstation • inspect this checkout
python3 hub.py run git-report
```

The sample report should show **150 spend, 10 purchases, 850 revenue and 5.6667× ROAS**. See [CSV mapping and formulas](knowledge/measurement.md). Project creation requires an explicit `--apply` and refuses existing destinations. Media inspection requires [ffprobe](https://ffmpeg.org/ffprobe.html). The seventh tool, [draft](knowledge/mac-32gb.md), requires a running Ollama instance and an installed model.

## Keep private work private

This is a **public repository**. Keep customer data, unpublished material, credentials and original media elsewhere. For temporary local work, `private/`, `.local/`, `outputs/` and `.env` are ignored. Git ignores are not encryption. Review staged paths and diffs before pushing. The MCP bridge serves committed guides only. CLI tools run with your local permissions.

## Maintain and extend

[Add a skill, plugin or reference](knowledge/integrations.md#extending-the-catalog). The catalog is rebuilt on each command. To update a clean checkout, run `git pull --ff-only`, review changes and repeat the checks.

```sh
python3 hub.py check
python3 -m unittest discover -s tests -v
git diff --check
```

Optional tests skip when ffprobe or the MCP SDK is missing. Mac-specific sysctl values and Ollama responses are mocked in the suite. Run doctor and the [local draft check](knowledge/mac-32gb.md) on your machine to confirm the real environment.
