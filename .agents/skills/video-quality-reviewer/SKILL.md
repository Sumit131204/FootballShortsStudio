---
name: video-quality-reviewer
description: >-
  Performs end-to-end technical and visual QA on rendered Shorts—checking
  resolution, FPS, duration, A/V sync, clipping, character consistency, scene
  continuity, and glitches—producing timestamped actionable feedback.
---

# Video Quality Reviewer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Enforce every gate in [PRODUCTION_QUALITY_CHECKLIST.md](../../../style-bibles/PRODUCTION_QUALITY_CHECKLIST.md) and [STYLE_CONFIG.json](../../../style-bibles/STYLE_CONFIG.json).

## V3 character construction
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Creative Direction V3
Use the V3 evidence rubric in scripts/quality.py. Cite inspected seconds per category and separate feasibility /5. Leave absent evidence unscored. Check muted causality, likeness without numbers, contacts, holds, visual depth and sound against picture. Keep independent gates. Follow the [studio standard](../../../style-bibles/CREATIVE_DIRECTION_V3.md).

## Activation Conditions
- Reviewing `draft_720x1280.mp4` or final `exports/<episode-slug>.mp4` prior to release approval.

## Required Inputs
- Rendered MP4 path, `storyboard.json`, and character `identity.json` files.

## Expected Outputs
- Timestamped QA report (`episodes/<episode-slug>/qa_report.md`) with the Phase C verdict and exact fix instructions.

## Character pipeline

Apply football-character-generator scoring to character assets. Inspect actual decoded switches for duplicate features, ghosting, alignment drift and contact. Log limits before release.

## Execution Procedure
1. Run `ffprobe` on the MP4 to verify exact technical compliance: `1080x1920` (final) or `720x1280` (draft), `30/1` FPS, `h264`, `yuv420p`, `aac`, `20.0–45.0s` duration.
2. Run `ffmpeg -af volumedetect` to verify audio is present and non-clipping (`use configured true peak and integrated loudness limits in quality.py`).
3. Extract a representative contact sheet (`ffmpeg` tile filter at 1–2 fps) plus key transition frames and inspect via `read_file`.
4. Check for: character off-model drift, transparent halo artifacts, missing props, text clipped by 9:16 Shorts UI, sudden jump glitches, or audio-visual desync.
5. Verify factual check (`football-fact-checker`) and license check (`copyright-and-licence-reviewer`) both passed.

## Relevant Tools
- `run_command` — `ffprobe`, `ffmpeg` (`volumedetect`, contact sheet frame extraction).
- `read_file` — inspect extracted PNG frames and `storyboard.json`.
- `write_file` — save `qa_report.md`.

## Quality Checks
- Every pass/fail item cites measured `ffprobe`/`ffmpeg` output or an inspected frame timestamp.
- Zero unverified assumptions about visual frames.

## Failure Handling
- On NEEDS_CORRECTION, route exact timestamped fixes directly to the responsible skill (`video-rendering-engineer`, `football-audio-designer`, or `football-animation-director`) and re-verify after re-render.

## Skill Dependencies
- Depends on: `video-rendering-engineer`, `character-consistency-manager`, `football-fact-checker`, `copyright-and-licence-reviewer`.
- Feeds into: `football-production-orchestrator`.

## Football Animation Example
- **QA Output:** NEEDS_CORRECTION on `ep01` draft: `ffprobe` passes (`1080x1920`, `30fps`, `31.2s`), but contact sheet frame at `00:18` shows referee's whistle layer clipped behind torso, and `volumedetect` shows `max_volume: +0.3 dB`. Routed back for z-order fix and `-2dB` headroom normalize.

## Output File Conventions
- `episodes/<episode-slug>/qa_report.md`

## Credit-Saving Instructions
- Inspect one compact contact sheet first; extract full-res individual frames only at suspicious timestamps.

## Directed production

Record timestamped frame evidence separately from real-time viewing and listening. Check AAC loudness, peaks, contacts, crop and drift. Write review.json only for the inspected clean draft. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## Phase C

Own both the timestamped creative critique and independent readiness decision. For review this Short, find problems in the latest preview or check before publishing, follow [Phase C](../../../docs/PHASE_C.md). Run quality.py first and after completing the evidence form. Only a passing final qualifies for manual upload. Use the four gate statuses for all work.

## C.1 acting and contact review

Record timecodes for mismatched gaze, abrupt swaps, untriggered states, emotion cycling, rigid motion, drifting feet, floating or doubled props, repeated coverage and shortened holds. Inspect contact neighbors and the entire muted cut where supported. Report playback limits. Separate numerical checks from perceived acting. See [acting choices and motion review](../../../style-bibles/PHASE_E.md) and [timing template](../../../templates/stories/acting.json).

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run quality. Record PASS or FAIL with a second and evidence for each reference_checks field in V3 review.json. Verify at phone size, mute, listening alone and combined. Keep technical gates independent.
