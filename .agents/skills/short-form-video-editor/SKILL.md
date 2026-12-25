---
name: short-form-video-editor
description: >-
  Assembles animated scenes, optimizes short-form pacing, trims dead air,
  synchronizes audio and readable safe-zone captions, and builds fast
  low-resolution drafts before final 1080x1920 rendering.
---

# Short-Form Video Editor

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Apply the [cue guide](../../../style-bibles/SOUND_DIRECTION_V3.md).

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Follow pacing, safe-zone caption, and `540x960` preview rules in [AUDIO_AND_EDITING_GUIDE.md](../../../style-bibles/AUDIO_AND_EDITING_GUIDE.md) and [CAMERA_AND_COMPOSITION_GUIDE.md](../../../style-bibles/CAMERA_AND_COMPOSITION_GUIDE.md).

## Activation Conditions
- Animated scene clips/frames and audio mix are ready to assemble into a cohesive 20–45s Short.
- Tightening pacing after `audience-retention-analyst` or `video-quality-reviewer` feedback.

## Required Inputs
- Scene renders/timelines in `episodes/<episode-slug>/scenes/` or `renders/`
- `episodes/<episode-slug>/audio/master_mix.wav` (or stem files)
- `episodes/<episode-slug>/storyboard.json`

## Expected Outputs
- Low-res preview assembly (`episodes/<episode-slug>/renders/draft_720x1280.mp4`) and finalized edit timeline (`episodes/<episode-slug>/edit_timeline.json`).

## Execution Procedure
1. Assemble scenes in strict storyboard order, trimming any dead lead-in frames (>0.2s static before action starts).
2. Check the opening for a legible question or conflict. Keep stillness when it makes a discovery easier to read.
3. Add optional high-contrast readable captions (only when dialogue/punchline text adds value), placed inside the Shorts vertical safe zone (avoiding bottom 25% and right 15% UI overlay).
4. Sync cuts to SFX impacts and music beats; tighten pauses that drag past 0.8s unless intentionally comedic/emotional.
5. Export a fast `720x1280` draft via `video-rendering-engineer` for review before committing to full `1080x1920` export.

## Relevant Tools
- `read_file` — inspect `storyboard.json` and retention/QA notes.
- `write_file` — save `edit_timeline.json` or FFmpeg filtergraph/concat list.
- `run_command` — run `ffmpeg` draft assembly and subtitle burn-in (`drawtext` / `.ass`).

## Quality Checks
- Total runtime is strictly 20–45 seconds with crisp opening and clean loopable/punchy ending.
- Captions use free licensed fonts, crisp outline/drop shadow, and zero UI overlap.
- Audio and video stay in lockstep across all scene cuts.

## Failure Handling
- If scenes have mismatched frame rates or timebases during FFmpeg concat, normalize every clip to `fps=30,scale=1080:1920,format=yuv420p` before concatenating.

## Skill Dependencies
- Depends on: `football-animation-director`, `camera-and-motion-designer`, `football-audio-designer`.
- Feeds into: `video-rendering-engineer`, `audience-retention-analyst`, `video-quality-reviewer`.

## Football Animation Example
- **Optimization:** Draft v1 ran `39.5s` with a `1.4s` slow walk before the penalty setup; trimmed walk to `0.4s` and snapped directly to the striker sweating on the spot, cutting draft to `35.0s` with stronger 0–3s energy.

## Output File Conventions
- `episodes/<episode-slug>/edit_timeline.json`
- `episodes/<episode-slug>/renders/draft_720x1280.mp4`

## Credit-Saving Instructions
- Iterate pacing on fast `720x1280` (`-preset ultrafast`) drafts before calling final `1080x1920` rendering.

## Directed production

Own motivated edit boundaries, sound leads, captions and loop. Lock the cut on a readable change. Verify title facts and caption placement on mobile before final assembly. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run motion with the relevant study ID. Justify latency from new information. Check foot or hand contact across release and inspect held drawings before adding camera movement.

