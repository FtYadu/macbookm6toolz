# Build and review a small automation

1. Use **automation-design** to define one event, source, allowed destinations and idempotency key. Example: a new approved asset ID and version generate a proposed delivery manifest.
2. Build with a temporary folder and synthetic inputs. Preview the plan before writes. Replay the same ID twice and verify only one result.
3. Simulate an interrupted write and verify the next run reconciles state. Return a clear failure for invalid records. Keep credentials outside the repo.
4. Use **repo-review** for the change and tests. Use **knowledge-capture** to separate the general recipe from local deployment notes. Do not enable recurring execution as part of a dry run.
