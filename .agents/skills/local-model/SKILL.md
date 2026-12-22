---
name: local-model
description: Check Mac readiness and test a local Ollama drafting model with a small non-sensitive prompt.
---

# Local Model

1. Run `python3 hub.py doctor`. Record actual hardware, free disk, optional tools and running editing workload. Consult knowledge/mac-32gb.md.

2. Confirm the local server and model identity with the operator or ollama list. Verify local-only operation before using private inputs. Do not download a model as part of a check.

3. Pipe a synthetic short brief to `python3 hub.py run draft MODEL`. Compare two attempts against a factual checklist and note latency and memory pressure. Treat responses as untrusted text.

4. Report quality, omissions, machine impact and a recommendation. If unavailable, return the missing dependency and a manual drafting path. Never reroute to an external provider silently.
