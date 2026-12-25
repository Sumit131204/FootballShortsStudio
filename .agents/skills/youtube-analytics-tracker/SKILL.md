---
name: youtube-analytics-tracker
description: Track FootyToons YouTube Shorts with the existing Phase E1.1 monitor. Use for snapshot updates, checkpoint timing, growth and retention trends, review flags, Studio CSV imports, quota estimates, Windows task checks and collection recovery.
---

# FootyToons analytics tracking

Follow [studio rules](../../../AGENTS.md) and [Phase C](../../../docs/PHASE_C.md). Use [E1.1](../../../docs/PHASE_E1_1.md) for cadence, recovery, formulas, quota and cut evidence. Keep YouTube read-only. Routine collection stays in Python and Windows Task Scheduler. Never schedule an AI call, duplicate the task, expose credentials or overwrite history.

## Check tracking

Work from the project root in PowerShell. Start with cached evidence for status and trend requests.

~~~powershell
$py = '.\.venv\Scripts\python.exe'
& $py scripts/channel.py status
.\scripts\collection.ps1 Status
~~~

- Compare task state, last result and next trigger with monitor status, last discovery, last successful sync and the video's latest observation in analytics/footytoons.md. A successful idle check can leave snapshots unchanged. Compare failure timestamps with later successes.
- Use analytics/trends.json and analytics/review_queue.json filtered by video ID and observation time. If needed, inspect analytics/channel.sqlite3 in SQLite read-only mode. Rebuild stale reports offline with `& $py scripts/channel.py report`.
- For the next collection, use the earliest counter or owner due time across public linked uploads and the daily discovery deadline. Align to the first eligible scheduled trigger in the local timezone. Account for failure cooldowns. Report overdue or unknown when execution cannot be verified. Give the next video milestone separately.
- Verify milestones at 24, 48, 72, 168 and 720 hours from publication. During the first 72 hours expect three-hour counters and six-hour owner windows. Later use the reduced cadence in E1.1. Retain actual observation times across gaps.

## Take only the requested action

- To run or test the scheduled check, use `.\scripts\collection.ps1 Run`. Wait for a new LastRunTime and completion, then recheck status and evidence. Only a fresh authenticated read under the task account verifies DPAPI. Report an idle check as such. Change scheduling only when requested.
- For a requested live refresh or new upload discovery, use `& $py scripts/channel.py sync` once. Existing windows can be cached. Use `unlinked` for unmatched uploads and the [channel performance analyst](../channel-performance-analyst/SKILL.md) for registration or cross-episode creative analysis.
- For auth failures, verify the interactive Windows account and use `& $py scripts/channel.py health` when a live check is needed. Follow E1.1 for Testing grant expiry and interactive reauthorization. Stop on a channel mismatch. Let built-in retries handle transient errors. Distinguish comment access failures from counter collection failures.
- For a supplied Studio export, verify the video ID, period, units and actual observation timestamp with offset. Follow the [CSV template](../../../templates/footytoons-studio.csv) and E1.1 import guide. Pass the supplied file to `& $py scripts/channel.py import $path` with `--observed` if needed. Verify the studio source and timestamp. Keep unavailable fields blank and preserve the original export.

## Report the evidence

Give the video link, publication and observation times, current counters, interval length, views gained, actual views/hour and rate change where available. Include requested ratios, attributed subscriber conversion, engaged views, watch time and retention changes from comparable same-source observations. Label delayed data and short intervals. Never infer swipes, subscriber gains or missing zeros. Treat review flags as prompts for later inspection. Keep scene attribution blocked for inferred or mismatched cuts.

For operational checks include the last verified collection, next expected collection, limitations and any required recovery. Estimate quota from actual discovery pages and due reports when requested. Separate Data API units from Analytics requests.
