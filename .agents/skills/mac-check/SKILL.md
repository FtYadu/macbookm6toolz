---
name: mac-check
description: Diagnose storage pressure or a slow Mac during editing, inference and development.
---

# Mac Check

1. Run `python3 hub.py doctor` on the actual Mac. Collect the task, symptoms, storage location and time of onset. If the OS differs, flag that limitation.

2. Compare idle and reproducing states using Activity Monitor memory pressure, swap trend, CPU/GPU usage and free disk. Separate source-drive bottlenecks from memory pressure.

3. Test one reversible change at a time, such as pausing inference or using an existing proxy. Measure the same playback range or export duration again.

4. Return observations, likely bottleneck, a confidence estimate and next check. Leave system settings, caches, running processes and media intact unless changes were requested.
