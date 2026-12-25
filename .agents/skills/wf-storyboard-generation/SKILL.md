---
name: wf-storyboard-generation
description: >-
  Workflow for turning an approved football Short script into a timestamped
  9:16 storyboard JSON, missing-asset list, and Pillow contact sheet. Trigger
  via /wf-storyboard-generation or natural language.
---

# Workflow: Storyboard Generation

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

## Creative Direction V3
Apply the shot contract before generating or collecting any artwork. Match the selected script clock and carry shot IDs through the asset plan and animation. Follow the [studio standard](../../../style-bibles/CREATIVE_DIRECTION_V3.md).

## Steps
1. **Check Continuity & Assets:** Read `episodes/<slug>/story.md` and verify reusable rigs/expressions via [character-consistency-manager](../character-consistency-manager/SKILL.md).
2. **Build Timestamped Scene Plan:** Follow [storyboard-director](../storyboard-director/SKILL.md) to output contiguous 20–45s shots (`storyboard.json`, `storyboard.md`) with camera, pose, expression, and audio cues.
3. **Render Storyboard Contact Sheet:** Generate `episodes/<slug>/storyboard_sheet.png` locally via Python `Pillow`.
4. **Audit Hook & Pacing:** Run [audience-retention-analyst](../audience-retention-analyst/SKILL.md) on the storyboard before animating.
5. **Flag Missing Assets:** List any `[NEW ASSET NEEDED]` items for approval/creation and update `docs/PRODUCTION_STATE.md`.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run board with relevant evidence IDs. Inspect the read, hold, occlusion, palette and entry direction before fixing a shot or prompt. Match the chosen story only.

## Permanent library
Include separate view, gaze, season, outfit and shot-specific missing traits in library_requests. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.
