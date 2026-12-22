---
name: media-preflight
description: Inspect camera originals, codecs, dimensions, frame rates and audio before editing or delivery.
---

# Media Preflight

1. Identify the source folder and target edit or delivery spec. Run `python3 hub.py run inventory FOLDER` to check counts by extension. Record unreadable paths.

2. Run `python3 hub.py run probe FILE` on trusted samples from each camera, audio recorder and export type. Expand coverage for anomalies. If ffprobe is absent, request an NLE metadata report.

3. Compare rotation, dimensions, average frame rate, audio channels, sample rate, transfer and colour tags with the brief. Missing tags are unknown. Confirm sync and variable frame rate behaviour in the editor.

4. Return pass, warning or unknown per requirement with evidence and a proposed proxy or conform plan. State the sample size. Never change originals.
