---
name: storyboard-director
description: >-
  Converts approved football Short stories into timestamped vertical 9:16
  scene breakdowns specifying characters, poses, expressions, camera motion,
  audio cues, and missing assets, plus generates visual storyboard contact sheets.
---

# Storyboard Director

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Consult [CAMERA_AND_COMPOSITION_GUIDE.md](../../../style-bibles/CAMERA_AND_COMPOSITION_GUIDE.md), [BACKGROUND_DESIGN_GUIDE.md](../../../style-bibles/BACKGROUND_DESIGN_GUIDE.md), and [STYLE_CONFIG.json](../../../style-bibles/STYLE_CONFIG.json).

## Creative Direction V3
Complete the visual screenplay and shot contract for every timed scene before any artwork or collection. Include camera, positions, angles, eye targets, body keys, planes, prop contacts, exact reveals and transition frames, sound cues, emotional change and mute test. Follow the [studio standard](../../../style-bibles/CREATIVE_DIRECTION_V3.md).

## Activation Conditions
- An episode `story.md` is approved and ready to translate into production scenes.

## Required Inputs
- `episodes/<episode-slug>/story.md`
- Active style bible in `style-bibles/`
- Existing inventory in `assets/` (`characters/`, `backgrounds/`, `props/`, `expressions/`)

## Expected Outputs
- Timestamped scene plan in `episodes/<episode-slug>/storyboard.json` and `storyboard.md`.
- Missing-asset checklist distinguishing reusable vs. new assets needed.
- Visual storyboard contact sheet (`episodes/<episode-slug>/storyboard_sheet.png`) built locally via Python/Pillow.

## Character pipeline

Run football-character-generator on the complete story. Produce an absolute-frame asset_plan.json per episode using templates/characters/scene.json before commissioning variants.

## Execution Procedure
1. Read `story.md` and break it into sequential shots (`S01`, `S02`, ...) with exact `start_sec`, `end_sec`, and `duration_sec` summing to 20–45s.
2. For each shot, specify: characters, pose ID, expression ID, background ID, props, camera framing/motion (9:16 safe zones), dialogue/caption text, and SFX/music cue.
3. Cross-check every referenced asset against `assets/` and tag missing assets `[NEW ASSET NEEDED]`.
4. Verify visual continuity across cuts (screen direction, kit colors, ball position, lighting).
5. Run a lightweight Python (`Pillow`) script to render a clean annotated storyboard contact sheet (`storyboard_sheet.png`) showing shot numbers, timestamps, framing boxes, and action notes.

## Relevant Tools
- `read_file` — read `story.md`, style bible, and existing asset manifests.
- `write_file` — save `storyboard.json` and `storyboard.md`.
- `run_command` — run `.venv\Scripts\python.exe` with `Pillow` to generate `storyboard_sheet.png`.

## Quality Checks
- Timestamps are contiguous with zero gaps or overlaps; total duration is 20–45s.
- All text/faces sit inside vertical 9:16 YouTube Shorts safe margins (avoiding bottom UI and right-edge buttons).
- Every missing asset is explicitly listed before animation starts.

## Failure Handling
- If total duration exceeds 45s, tighten pause durations or merge redundant transition shots before exporting `storyboard.json`.

## Skill Dependencies
- Depends on: `football-comedy-writer` / `emotional-football-story-writer` / `dramatic-football-story-writer`, `character-consistency-manager`.
- Feeds into: `football-character-designer`, `character-rigging-engineer`, `football-animation-director`, `camera-and-motion-designer`, `football-audio-designer`.

## Football Animation Example
- **Input:** 30s comedy script *"VAR Checks Whether the Keeper's Hat Was Offside"*.
- **Output:** 8-shot `storyboard.json` (`0.0–3.0s` tight close-up ref squinting at pitch, `3.0–7.5s` VAR screen glow on face, ...), identifying 1 new prop (`var_monitor.svg`) while reusing existing `ref_rig` and `pitch_night_bg`.

## Output File Conventions
- `episodes/<episode-slug>/storyboard.json`
- `episodes/<episode-slug>/storyboard.md`
- `episodes/<episode-slug>/storyboard_sheet.png`

## Credit-Saving Instructions
- Generate the contact sheet procedurally with `Pillow` (free, zero AI image credits) rather than calling `image-generator` for rough storyboard panels.

## C.1 acting and contact review

State the new information earned by each cut. Establish screen direction, then choose a close contact, wider outcome or delayed listener view where useful. Preserve a known landmark and match gaze across a pose replacement. Review three similar framings together. See [acting choices and motion review](../../../style-bibles/PHASE_E.md) and [timing template](../../../templates/stories/acting.json).

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run board with relevant evidence IDs. Inspect the read, hold, occlusion, palette and entry direction before fixing a shot or prompt. Match the chosen story only.

## Original environments

For selected work inspect the [scene studies](../../../research/reference-intelligence/storytelling/STORIES.md) and the matching timestamped sheet via reference_guide.py board. Document the required action lane, foreground obstruction, midground contact plane, background contrast, entry side, horizon and a continuity anchor. Recompose the location for this incident with fresh geometry and props. The captured frames remain internal evidence only. Never use them as backplates, traced layouts, prompt images or export assets.
