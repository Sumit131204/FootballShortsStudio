# FootyToons | Phase E1

Run in E:/FootballShortsStudio under the Windows account that granted access.

```powershell
$py = '.\.venv\Scripts\python.exe'
& $py scripts/channel.py connect
& $py scripts/channel.py sync
# For troubleshooting only
& $py scripts/channel.py health
# Rebuild reports without network access
& $py scripts/channel.py report
```

Use connect for initial consent or renewal only. The existing desktop client in E:/FootyToonsSecrets/client_secret.json belongs to footytoons-studio. Never copy it into the workspace. [Google desktop OAuth](https://developers.google.com/identity/protocols/oauth2/native-app) uses local loopback, a random state and PKCE. Only youtube.readonly and yt-analytics.readonly are accepted. The same Windows user can decrypt the LocalAppData DPAPI vault. See [Phase C](PHASE_C.md) for revocation and data removal. On testing restrictions use [Audience](https://console.cloud.google.com/auth/audience?project=footytoons-studio) to add the signing-in account as a test user. Reconnect after grant expiry or revocation. Stop on wrong identity. Each sync checks [mine](https://developers.google.com/youtube/v3/docs/channels/list) and pins the channel ID.

## Evidence

The existing SQLite ledger keeps timestamped observations. Review analytics/footytoons.md for channel totals, source times, current checkpoint status, next check and scene samples. analytics/report.md and creative_learning.json retain matched comparisons and bounded story inputs. Channel totals are the last verified profile. A failed sync leaves older evidence in place. Check verified time before use.

The owner reported publication separately from the blocked local release review. Only a unique public Ronaldo or CR7 plus Pele title within one second of the fingerprinted 40 s master qualifies for automatic tracking. Confirm the cut before drawing conclusions. The Phase D linkage has no release authority. For ambiguous matches inspect unlinked uploads and verify the ID and cut with the owner. No metadata changes.

[E1.1](PHASE_E1_1.md) supersedes the original cadence and scene alignment guidance. The task is active. Use the E1.1 schedule and recovery instructions.

[Channel report combinations](https://developers.google.com/youtube/analytics/channel_reports) use a single video filter. Separate summary, country, deviceType, insightTrafficSourceType, insightPlaybackLocationType and elapsedVideoTimeRatio queries prevent incompatible groupings. [SHORTS_FEED](https://developers.google.com/youtube/analytics/dimensions) playback views and engaged views differ from SHORTS traffic referrals. Neither measures swipes. [Watch ratios](https://developers.google.com/youtube/analytics/metrics) can exceed one. Missing rows may reflect delay or privacy limits. Only explicit zero counts mean zero. Watch time is in minutes, mean duration in seconds. [Reporting lag](https://developers.google.com/youtube/analytics/reference/reports/query) varies by metric.

For missing metrics use YouTube Studio > Analytics > Advanced mode, select that Short and its publication-to-observation period, then export CSV where offered. If percentages appear only on the Shorts engagement card, transcribe only displayed values into a UTF-8 CSV with Content,Stayed to watch (%),Swiped away (%) and the video ID. Leave missing cells blank. Import with the actual observation timestamp and offset using Phase C. Keep breakdowns separate from cumulative totals.

## Scene review

Read the Phase D composition, motion cuts, storyboard and audio plan together. Check first-second recognition, trophy framing and story clarity, the interrupted shout at 3 s, the contrast in effort near 18.93 s, dialogue and pause near 29.5 s, the second interruption at 35.5 s, silent acting through 38.8 s and the return to training. Inspect the ending against the opening before proposing a loop. Compare neighboring watch ratios and audience mix. One curve cannot isolate the effect of a joke, gesture, composition, sound or line. Treat changes as questions for the next original story. Keep five distinct choices.
