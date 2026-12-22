---
name: automation-design
description: Design a repeatable workflow for file intake, content approvals or business operations.
---

# Automation Design

1. Map trigger, event ID, owner, expected volume, deadline and destination. Identify the minimum fields that must cross system boundaries.

2. Draw the happy path and failure branches. Choose an idempotency key, a durable completion record and a manual review destination. Split read-only collection from writes.

3. Use synthetic examples for success, duplicate delivery, missing data, rate limits and a timeout after a remote write. Reconcile uncertain writes before retrying.

4. Return a field map, execution sequence, permission list, dry-run evidence and rollback procedure. Explicitly identify any action that would send, publish or spend.
