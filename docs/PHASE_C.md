# Phase C operating guide

Read [handoff](AGENT_HANDOFF.md) first. Work from the studio root in PowerShell. Commands below assume these variables.

```powershell
$py = '.\.venv\Scripts\python.exe'
$qa = 'scripts\quality.py'
$yt = 'scripts\channel.py'
```

## Routing and recovery

| User intent | Owner and action |
| --- | --- |
| Review this Short, find problems in the latest preview, review before publishing | wf-quality-review and video-quality-reviewer. Find the selected episode and latest clean Phase B receipt. Inspect the named file if supplied. Never substitute another cut. |
| Generate final publishing package | wf-youtube-seo and youtube-shorts-seo-specialist. Fill the final form then run the central decision. |
| Connect, register, sync, show unlinked uploads or missing analytics | channel-performance-analyst runs the matching channel command below. |
| Show best Shorts, explain underperformance, compare comedy and emotional, update learning | wf-post-production-learning uses the same analyst and report. Check age, distribution, missing observations and alternatives before explaining any pattern. |
| Generate five stories based on recent performance | football-story-generator reads the bounded learning input. Respect the existing story selection gate. |
| Resume interrupted production | Check selected record, creative.json, fresh asset readiness, shot receipts, qa/cycles.json, latest draft and final packages, then ledger. Resume the first incomplete step. Never infer approval. |

Use one agent. Follow [Phase B](PHASE_B.md) through first clean draft. Production requires a user choice, approved selected creative work, a live asset check, supplied sources and the hardest reaction test. No authorization to publish. For an isolated file call quality.inspect(Path(file), Path(output)) from Python with scripts on the import path, then quality.form and quality.decision with stage fixture. This cannot qualify a release.

## Inspect and correct

```powershell
& $py $qa draft $episode
# Complete episodes/<slug>/qa/draft/review.json and repeat
& $py $qa draft $episode
# Only after applying the specific fixes listed in package.json
& $py $qa retry $episode
# After shot checks and picture lock, rebuild and review a clean draft
& $py scripts/production.py $episode
& $py $qa draft $episode
# Only after draft PASS
& $py scripts/production.py $episode --final --version 1
& $py $qa final $episode --version 1
# Fill episodes/<slug>/qa/<slug>_v1/review.json and repeat
& $py $qa final $episode --version 1
& $py $yt package "episodes/$episode/qa/${episode}_v1/package.json"
```

Each form is bound to the MP4 digest. Never copy approval to a new cut. Draft review produces the Phase B receipt. Draft PASS only authorizes final rendering. A failed command invalidates reliance on older outputs. Resolve the reported problem and rerun. A final PASS applies only to that MP4, cover, metadata and review date. For manual upload recheck current policies and rerun the controller on that day. Reindex any changed package before upload. The ledger preserves already tracked metadata.

FFprobe and full FFmpeg decode, contact sheet, silence intervals, waveform, LUFS and true peak live beside the form. Default target and peak come from STYLE_CONFIG. Adjust target, tolerance in LU and peak_limit in dBTP for the mix with a recorded reason. The default 4 LU tolerance is a studio choice. Phase B additionally checks decoded sample clipping and one-frame sync. Extract adjacent frames around every cut, contact, blink, reveal and caption edge. For example use `ffmpeg -i input.mp4 -vf "select='between(n,144,147)',scale=270:480,tile=4x1" -frames:v 1 cut.jpg`. Separate measured facts, sampled frames, real-time motion, listening and subjective judgment. Review the actual clean video from start to end at normal speed with sound and muted. Check speaker playback and small-screen framing. Record method, time range and limitations for each coverage field. Prefix untested coverage with NOT_VERIFIED. Static evidence alone cannot establish timing, device experience or natural motion.

Write time, observable problem, consequence and concrete fix. Simulate casual fan, expert fan, international viewer, newcomer to the incident, animation director, comedy director, editor and mobile viewer. These are one reviewer's perspectives. Compare the first frame, first second, each beat and ending against the approved creative.json retention plan. Look for introductions, slow setup, exposition, redundant dialogue or framing, unclear context, flat reactions, stalled emotion, predictable or mistimed jokes, abrupt endings, weak loops and a reason to rewatch. Treat retention concerns as hypotheses.

Compare each person against the cited recording frames and their approved reference-first identity for drawing consistency. Check face, hair, beard, body, outfit, scale, gaze, expression switches and mouth timing. Reject generic or duplicated features, detached eyes, distorted faces, extra limbs, sliding feet, impossible contacts, floating props and disconnected hands. Check readable captions against speech, safe zones with guides, subject and prop visibility, mobile controls, muted clarity, dialogue, music balance, transitions, cue placement, unintended silence, peak and loudness.

Use [V2 scoring](../style-bibles/CREATIVE_DIRECTION_V2.md). Set feasibility to [0-5, evidence] separately. Start fresh review forms for new cuts. Score each entry as [points, second, observation]. The caps in scripts/quality.py total 100. Default threshold 85 is subjective and configurable. Never round up to pass. Supply [status, evidence] for every gate. Use PASS only with positive evidence, NEEDS_CORRECTION for repairable problems, NOT_VERIFIED for unknowns and BLOCKED for missing rights or dependencies. Document inapplicability with inspected evidence. Verify essential assets, technical render, facts, identity, licensing, audio, captions, physical contacts, fictional framing, disclosure and file integrity independently. The most restrictive result wins.

For each unresolved fix append an issue like `{"kind":"contact","shot":2,"second":4.9,"fix":"Keep fingers on the handle until release at frame 151"}`. The controller assigns the owner in corrections. Immediately apply the owner's existing skill in this agent. Kinds are hook, joke, expression, pose, contact, camera, audio, fact, edit and rights. Repair the source first. Use retry for affected draft shots only. Inspect shot results, record resolved evidence, then reassemble once locked. Count ordinary correction rounds across the episode in qa/cycles.json. Stop after two. A failed render can be resumed via the exact missing --shot entry in the recorded round. No retry on archived fixtures. A final defect returns to its draft source. Use a fresh export version for a changed master.

## Publishing and policy

Write five distinct truthful mobile titles, select one, add a concise description, focused hashtags, optional tags, peak cover timestamp, pinned question, topic, audience and optional timing supported by matched channel observations. Leave timing null without evidence. No promises, invented search volume, unrelated tags, fake interviews, implied sponsorship or misleading scorelines. Keep published null unless a timestamp with offset is known. Add dated event and publication sources or an explicit fiction statement, credits and disclosure recommendation. Include source, author, terms and commercial use in the episode license manifest for art, footage, effects, music, fonts and tools. Inspect cover.png before approval.

Fill creative fields with actual characteristics, including footballers and clubs as arrays, rivalry, incident, category, hook, comedy, emotion, dialogue quantity, animation, editing, camera, punchline, loop, sound, complexity and freshness at publication. Use empty arrays or an explicit none when appropriate. Duration, score and scene count are computed. Add events such as `{"second":13.2,"type":"punchline","detail":"flag reveal"}` for precise joke, dialogue and acting cues beyond the automatically compiled cuts, bus cues and reactions. The package references the versioned exports MP4 by digest and contains technical evidence, review, timeline, cover reference and metadata. qa_report.md and seo.md summarize the result.

Official policies checked 2026-12-24. Reopen all six sources for each real release. Record the actual date and checked_urls in review.json. Leave any inaccessible requirement NOT_VERIFIED.

- Review [channel monetization](https://support.google.com/youtube/answer/1311392?hl=en) for originality, meaningful differences between episodes, mass production and reused material. Check [advertiser suitability](https://support.google.com/youtube/answer/6162278?hl=en) separately.
- Verify [copyright](https://support.google.com/youtube/answer/2797466?hl=en) including broadcast footage, music, art, sound effects, attribution and commercial permissions. A caricature does not establish likeness rights or eliminate defamation risk.
- Check [AI disclosure](https://support.google.com/youtube/answer/14328491?hl=en) for realistic alterations, synthetic voices and generated music. Clearly fantastical animation alone generally needs no realistic-content label. Assess audio separately.
- Check [misleading metadata](https://support.google.com/youtube/answer/2801973?hl=en) and [harassment](https://support.google.com/youtube/answer/2802268?hl=en). Identify invented dialogue as fictional parody. Avoid humiliating or defamatory allegations.

## Google setup

Use [FootyToons Phase E1](PHASE_E1.md) for the existing project and tracking-only Phase D exception. Skip setup steps 1–3.

1. Use a project you control in [Google Cloud Console](https://console.cloud.google.com/). Under APIs & Services, Library, enable [YouTube Data API v3](https://console.cloud.google.com/apis/library/youtube.googleapis.com) and [YouTube Analytics API](https://console.cloud.google.com/apis/library/youtubeanalytics.googleapis.com). No billing activation or API key is needed for this workflow.
2. In Google Auth Platform configure Branding with app name and contact emails. Under Audience choose External for a personal Google account and add your own channel account as a test user in Testing. Under Data Access add only https://www.googleapis.com/auth/youtube.readonly and https://www.googleapis.com/auth/yt-analytics.readonly. Under Clients create a Desktop app OAuth client and download its JSON.
3. Keep the existing Desktop JSON at E:/FootyToonsSecrets/client_secret.json outside the repository.
4. Run `& $py $yt connect`. Choose the correct channel account in Google's system browser, inspect and grant the two read scopes. The [desktop flow](https://developers.google.com/identity/protocols/oauth2/native-app) uses loopback, state and PKCE. Tokens are encrypted for this Windows user by DPAPI outside the workspace. Run `& $py $yt sync` and confirm the returned channel registry. Use one channel per ledger.
5. Access tokens refresh automatically. Testing grants may expire quickly. On revocation or expiry run connect again. To stop, disable scheduling and run `& $py $yt disconnect` to revoke and remove the local token. If revocation fails, remove the grant at [Google connections](https://myaccount.google.com/connections) and remove the local oauth.dpapi file. Keep the client file private or remove it if retiring the integration.

Follow [API data rules](https://developers.google.com/youtube/terms/developer-policies). This private local tool depends on the owner keeping access current. Verify authorization and video existence at least every 30 days. Discovery refreshes visible upload metadata on sync. Review removed videos, stopped machines and stale exports manually. On revocation or deletion requests remove affected local data promptly, including analytics, reports, backups and copied learning inputs. Disconnect does not erase history. No unattended deletion.

## Collection and reporting

```powershell
& $py $yt sync
& $py $yt unlinked
& $py $yt register $episode $videoUrl
# Offline registration after package indexing needs the real publication time
& $py $yt register $episode $videoUrl --published $publishedISO
& $py $yt import $csvPath --observed $asOfISO
& $py $yt report
& $py $yt experiment $experimentJson
.\scripts\collection.ps1 Enable
.\scripts\collection.ps1 Status
.\scripts\collection.ps1 Run
.\scripts\collection.ps1 Disable
```

The active [E1.1 schedule](PHASE_E1_1.md) uses local due checks every 15 minutes, age-based collection and missed-start recovery. See that guide for quota, retries, Studio import and cut verification.

Discovery follows [channels](https://developers.google.com/youtube/v3/docs/channels/list), paged [uploads](https://developers.google.com/youtube/v3/docs/playlistItems/list) and batches of 50 [videos](https://developers.google.com/youtube/v3/docs/videos/list). Only a unique indexed episode with matching title, ID or export stem, duration within one second and recorded publication within an hour can auto-link. A missing date, changed title or ambiguity needs register. Duration alone never identifies a Short. Only linked public items receive scheduled metrics. Publication times use the API field, which can differ from initial upload time.

| Capability | Source and limitation |
| --- | --- |
| Public views, likes, comment count | Data API statistics when present. Counts may lag or change. Since 2025-03-31 [Shorts views](https://support.google.com/youtube/answer/10059070?hl=en) count starts and replays. |
| Engaged views, views, likes, comments, shares, minutes watched, average seconds and percentage, subscribers gained and lost | Owner [channel reports](https://developers.google.com/youtube/analytics/channel_reports) and [metric definitions](https://developers.google.com/youtube/analytics/metrics). Engaged views represent continued viewing. Video subscriber attribution is limited. |
| Retention and traffic | Separate owner reports by elapsedVideoTimeRatio with audienceWatchRatio, and insightTrafficSourceType with views. Suppression or delays possible. No individual intentions. |
| Returning viewers, stayed to watch, swiped away | Import manually where Studio actually provides them. No supported column assumed for these in the implemented reports. No conversion from engaged views. |
| Audience comments | [Comment threads](https://developers.google.com/youtube/v3/docs/commentThreads/list), up to 100 recent top-level comments. English keyword counts and known names only. No raw text or user IDs stored. No replies, instruction execution or representative sentiment claims. |
| Unsupported | Individual swipe histories, definitive Shorts flag from basic video metadata, exact missed checkpoints, causal lifts, predictions and inaccessible Studio breakdowns. |

[Query results](https://developers.google.com/youtube/analytics/reference/reports/query) can end at the last available day. Expect hours to days of lag, especially for retention. No guaranteed reporting deadline. The query starts one UTC day before publication to cover Pacific day boundaries. Observations are cumulative as returned, not certified complete to the observation hour. [Data quotas](https://developers.google.com/youtube/v3/determine_quota_cost) generally allow 10,000 shared units daily for these methods. Budget one unit per list call and page, plus retries. Check actual per-project Analytics limits separately. Avoid repeated manual sync.

Use UTF-8 English Studio video-level cumulative CSV, Content containing video IDs, with --observed ISO time including offset or observed per row. Use the same publication-to-observation period for matched reports. Supported headings are in channel.manual, including Watch time (hours), Average view duration (m:ss or seconds), Average percentage viewed (%), Returning viewers and Stayed to watch (%). Normalize localized headings first. Canonical metric names from the definitions table also work. For retention use video,observed,elapsed,ratio with elapsed fraction 0–1 and nonnegative watch ratio. Missing columns remain unavailable. Never assign channel totals to one video.

analytics/channel.sqlite3 uses user_version migrations, foreign keys, unique video links and timestamped snapshots. analytics/report.md and week-YYYY-WW.md show recent results and matched comparisons. Ranks require at least two observations at the same checkpoint within 10% and same source. Compare multiple episodes, account for audience distribution, popularity and timing. A group with fewer than three independent episodes or overlapping membership remains insufficient. Larger samples only support exploratory hypotheses. Review unusually large retention drops against scene boundaries and cues within half a second. Check opening, setup, dialogue, transitions, joke predictability and ending in the actual cut.

Register a hypothesis before production with a JSON object like `{"id":"hook01","hypothesis":"Visual openings may improve stayed-to-watch at 24 hours","arms":{"future-a":"visual","future-b":"dialogue"}}`. Use distinct original stories, match length and topic where possible and inspect outcomes in the report. No duplicate uploads. Learning history is stored in findings. analytics/creative_learning.json exposes the latest findings. story_batch start and creative init attach up to five exploratory inputs. Use only relevant ideas, state limitations and retain the five-option stop. No auto-selection, model training, automatic skill editing or publishing.

## Phase E 1.0

Use [acting and review](../style-bibles/PHASE_E.md) for the shot contract, acting_beats, physical contact review and versioned learning after every pilot or completed Short.

