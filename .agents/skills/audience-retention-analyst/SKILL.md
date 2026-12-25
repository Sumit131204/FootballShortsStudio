---
name: audience-retention-analyst
description: >-
  Evaluates first-frame clarity, 0-3s hook strength, pacing, visual variety,
  boring spots, punchline payoff, and rewatchability of scripts or draft Shorts,
  distinguishing creative critique from actual YouTube retention data.
---

# Audience Retention Analyst

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Follow the evidence stages in [AUDIENCE_RETENTION_GUIDE.md](../../../style-bibles/AUDIENCE_RETENTION_GUIDE.md).

## Creative Direction V3
Compare written hooks by football relevance, feeling, curiosity and clarity. Log cost separately. Use shot evidence for muted comprehension. Never claim predictive scores. Follow the [studio standard](../../../style-bibles/CREATIVE_DIRECTION_V3.md).

## Activation Conditions
- Reviewing a `story.md`, `storyboard.json`, or `draft_720x1280.mp4` before final export.

## Required Inputs
- Episode `story.md`, `storyboard.json`, or draft MP4 / contact sheet.

## Expected Outputs
- Creative pacing & hook audit in `episodes/<episode-slug>/retention_audit.md` explicitly marked as **Creative Assessment (Not Real YouTube Retention Data)**.

## Execution Procedure
1. Inspect Frame 1 (0.0s) and the 0.0–3.0s hook: is the conflict, character emotion, or visual gag readable within half a second?
2. Inspect long holds for stalled information. Preserve purposeful silence and anticipation.
3. Evaluate emotional/comedic arc and ending punchline: does the final second reward rewatching or loop cleanly back to Frame 1?
4. Output timestamped trim/fix recommendations (e.g., *"Cut 0.9s walk-in at 0:04; open straight on ref glaring"*).
5. Clearly state that scores/assessments are editorial heuristics, not measured YouTube Analytics.

## Relevant Tools
- `read_file` — inspect `story.md`, `storyboard.json`, or draft contact sheet PNG.
- `run_command` — extract 1-fps contact sheet of draft MP4 via `ffmpeg` if reviewing video.
- `write_file` — save `retention_audit.md`.

## Quality Checks
- Feedback cites specific timestamps and concrete fixes.
- Zero fabricated retention percentages (`"predicted 84% retention"` is forbidden).

## Failure Handling
- If reviewing only text (`story.md`) without rendered frames, note `Visuals not yet rendered — text pacing review only`.

## Skill Dependencies
- Depends on: `storyboard-director` or `short-form-video-editor`.
- Feeds into: `short-form-video-editor`, `channel-performance-analyst`.

## Football Animation Example
- **Audit Finding:** On `ep01` draft, seconds `0:08–0:13` hold a 5s static wide shot of players arguing while dialogue plays. Recommendation: split into two 1.5s reaction close-ups with escalating eyebrow twitch and cut 2.0s of filler words.

## Output File Conventions
- `episodes/<episode-slug>/retention_audit.md`

## Credit-Saving Instructions
- Audit pacing at `story.md` and `storyboard_sheet.png` stage first so boring beats are cut before spending animation/render effort.

## Selected screenplay retention engineering

Before assets, compare three distinct opening situations in creative.json. Stage a recognizable face, emotion, football cue and immediate problem in a readable vertical frame. Specify what changes by one second and the question by second three. Remove logos, greetings, empty wides, black fades and title delays. Rate each dimension 0 absent, 1 partial, 2 clear. Use the hook command. Only merit dimensions count. It excludes merit zeros, then favors merit total, readability, curiosity and finally earlier order. Record why the winner earns its cost.

For each timed scene track the prior question answered or next one raised. Record a specific timestamped trim, replacement or justified hold in retention. Check context, conflict, eyelines, escalation, visual variety, prediction, pauses, dialogue length and payoff. Cut repeated information and test a less obvious but seeded ending. Avoid arbitrary camera moves. Read muted without news context and supply visible evidence for every mute field. Repair speech-only dependencies, retain useful short English and legible captions. Record share and replay evidence including weak spots. No forced loops or bait. Treat predictions as hypotheses until channel analytics arrive.

## C.1 acting and contact review

Test whether removing the opening loses any premise. Compare adjacent montage shots for changed effort, information and cost. Mark where the viewer can infer the punchline. Preserve useful silence and recommend a loop only if it keeps the final choice legible. Treat predictions as editorial judgments. See [acting choices and motion review](../../../style-bibles/PHASE_E.md) and [timing template](../../../templates/stories/acting.json).

## FootyToons audience evidence

Use [Phase E1](../../../docs/PHASE_E1.md) and analytics/footytoons.md alongside the Phase C report. Verify observation age, source and exact cut before interpreting a scene. Compare hook, emotion, comic timing and pacing across independent episodes. A single Short suggests a test only. Preserve contrasting story options and explicit selection. Never infer swipes from views or attribute a drop to a cue without evidence.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run board with relevant evidence IDs. Inspect the read, hold, occlusion, palette and entry direction before fixing a shot or prompt. Match the chosen story only.
