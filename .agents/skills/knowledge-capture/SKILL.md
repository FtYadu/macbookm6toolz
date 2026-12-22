---
name: knowledge-capture
description: Distil a finished task into a reusable guide or a private project handoff.
---

# Knowledge Capture

1. Separate durable technique from project-specific facts. Use templates/handoff.md for private notes and keep them outside Git or in private/.

2. For reusable knowledge, extract preconditions, a worked synthetic example, failure cases, verification and source dates. Strip personal details, customer identifiers and secrets.

3. Search `python3 hub.py list` for overlap before creating knowledge/slug.md. Start with a descriptive H1, then add links to relevant guides. Check for contradictory advice.

4. Run the catalog checks, review the diff for sensitive data and return the path and outstanding assumptions. Commit only approved public content.
