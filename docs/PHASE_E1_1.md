# FootyToons automatic monitoring | E1.1

Enabled 25 December 2026 on the signed-in Windows account. Run from E:/FootballShortsStudio. The existing channel.py, youtube_read.py, channel.sqlite3, Phase C reports and DPAPI vault remain in use. No upload, metadata write, comment reply, model call or cloud scheduler.

## Schedule and recovery

FootballShortsStudio-Analytics runs the virtual environment's Python with scripts/channel.py monitor every 15 minutes at local minutes 03, 18, 33 and 48 plus 30 seconds. These are local eligibility checks. The first activation took an extra counter sample. Public linked videos follow UTC publication age, including when the first observation is late.

| Age | Counter windows | Six owner reports |
| --- | --- | --- |
| Before 72 h | Every 3 h | Every 6 h, including fresh queries after successful results |
| 72 h through day 7 | 72, 96, 120, 144, 168 h | Same |
| After day 7 | Days 14, 21, 28, 30 then weekly from day 30 | Same |

Milestones include 24, 48, 72, 168 and 720 hours. A late first sample can shorten the next interval. Each check uses the latest due window only. No reconstruction of missed measurements. At most one routine discovery daily when no linked video is due. Run sync promptly after publishing or registering a new upload so discovery starts early. Only public linked uploads receive detailed tracking.

Interactive limited account required. Sleep, shutdown, sign-out, unavailable drive or network can delay collection. Missed starts are eligible on return. Overlap is disabled. Transient HTTP and network errors receive up to three attempts. Discovery or authentication failures cool down for an hour. Empty reports and individual failed queries retry in the next detail window or daily within a longer window until superseded or marked unavailable after 48 h past its start. Comment text sampling is optional at milestones. A 403 stops further text attempts for that video during this schedule. Video comment counts remain independent. No rows can mean delay or privacy suppression. Check status even when a later idle task exits successfully.

~~~powershell
$py = '.\.venv\Scripts\python.exe'
.\scripts\collection.ps1 Status
& $py scripts/channel.py status
.\scripts\collection.ps1 Run
# Run requests a due check. To pause or restore use Disable or Enable.
~~~

For an external app in Testing, [Google's refresh token rule](https://developers.google.com/identity/protocols/oauth2#expiration) gives these YouTube grants seven days from issuance. Access tokens refresh automatically while the grant remains valid. Exact expiry depends on grant issuance and revocation. Do not schedule consent. On expiration, revocation, persistent 401 or Reconnect, sign in as the same Windows user and run the following interactively.

~~~powershell
& $py scripts/channel.py connect
& $py scripts/channel.py health
& $py scripts/channel.py sync
~~~

Choose FootyToons and grant only youtube.readonly and yt-analytics.readonly. Verify UC5mUUQBvvxZYIP5nbI_5LBg before sync. Stop for identity mismatch. Keep the original desktop client and DPAPI vault outside the project. See [E1](PHASE_E1.md) for test users and [Phase C](PHASE_C.md) for revocation. Monitor status records scheduled work separately from manual sync.

## Manual Studio observations

Open Studio Analytics for the individual Short. Select the publication-to-observation period. Export Advanced mode CSV or copy only displayed values into a copy of [the template](../templates/footytoons-studio.csv). Use UTF-8 comma-separated English headers. Use Content = SwVb5C6cTCQ for this upload. Set observed to the actual ISO timestamp including offset on each row, or supply --observed for a file with one observation time. Leave unknowns blank. Use 65 for 65%, hours for watch time, mm:ss or seconds for average duration. Do not derive swipes. For an exported retention curve use one row per elapsed fraction from 0 to 1 and ratio in units of 1.0 for 100%. Import each complete curve together. Do not mix breakdowns with cumulative totals.

~~~powershell
& $py scripts/channel.py import .\analytics\studio-copy.csv
& $py scripts/channel.py report
~~~

Check analytics/footytoons.md for the studio source and observation time. Repeating identical data is safe. Conflicts at the same timestamp are rejected. Raw API and Studio history stays separate. No live Studio data was supplied during activation.

## Reading the evidence

analytics/trends.json compares successive observations within video and source. Missing metrics stay absent. Public counter change divided by actual elapsed hours gives interval speed. Rate change divided by hours between interval midpoints gives acceleration. Negative view revisions remain visible. Likes, comments, engaged views and gained subscribers use same-row views as denominator, per 100. Owner analytics are cumulative and may lag. Average duration changes are seconds, watch time changes minutes and average viewed changes percentage points. Retention compares the largest absolute watch-ratio shift at matching elapsed fractions only.

analytics/review_queue.json lists heuristic flags for later human or AI review. Thresholds chosen for triage are a rate shift of at least 50% and 10 views/h, a negative counter change, 10 percentage points of average viewed or 0.10 watch ratio. These are descriptive, with no statistical significance claim. Short intervals are noisy.

## Activation evidence and cost

On 25 December 2026 at 10:17:12 IST the actual scheduled task ran under sumit, exited 0 and verified FootyToons via the DPAPI grant. SQLite retained 04:39:39 UTC and added 04:47:13 UTC, 730 to 748 views, 32 likes and 8 comments. The next age boundary is 12 h at 12:18:18 IST, eligible at 12:18:30. The first 24 h checkpoint is 26 December at 00:18:18 IST.

With one uploads page, three [Data API list units](https://developers.google.com/youtube/data/determine_quota_cost) per discovery give 24 units/day early, around 3/day later plus optional comment reads, retries and manual checks. Each extra populated page adds two units per discovery. Separate Analytics requests per video total 24/day early, six/day through day seven, then six per scheduled detail window plus delayed retries. Project usage can vary.

## Cut investigation | 25 December 2026

[Upload](https://www.youtube.com/watch?v=SwVb5C6cTCQ) published 24 December 18:48:18 UTC. Owner [video fields](https://developers.google.com/youtube/data/reference/rest/v3/videos) returned PT41S, 10,815,739 bytes, 540x960 and 30 fps. Filename and durationMs were absent. Local FFprobe showed 40.000 s audio, video and container, zero start and 1,200 frames at 30 fps for both candidates.

- exports/ronaldo_pele_preview_v4.mp4 matches the uploaded dimensions and byte count. It is identical to phase_c/v4/corrected.mp4 by SHA-256 E9595AC221D9570B3041CB92F272E9697DEC382CEFE920BD8FE9EF3040583AF0.
- exports/final/ronaldo_pele_never_ending_race_FINAL.mp4 is 1080x1920 and 24,541,424 bytes, SHA-256 DC36B0CD53231B908CB9D04B02DB7C169911DD526D3768C2E63BCEB332759D77.

The evidence strongly favors v4. Size alone cannot establish identical frames or explain the extra reported second. Keep scene mapping blocked in both reports until the uploaded source and its edit timeline are verified against the opening, cuts and ending. Do not stretch the Phase D timeline or assume a one-second offset. Release review remains unchanged.
