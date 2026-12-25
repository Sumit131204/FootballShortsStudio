---
name: wf-character-creation
description: >-
  Workflow for designing, prompt-engineering, consistency-checking, and rigging
  reusable 2D football caricature characters. Trigger via /wf-character-creation
  or natural language.
---

# Workflow: Character Creation

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

## Reference-first characters
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Real-player continuity

Use authorized supplied material for public-figure animation. Check the approved master against the face silhouette, hairline, brows, nose, beard, kit and proportions before rigging. Reuse that master across all shots. Test eye, brow and mouth changes at phone size against the source. When the required likeness is unavailable, document the exact intake path and still-art brief, identify any stand-in on screen and retain draft status.

## Character pipeline

Start with football-character-generator. Read all story beats before selecting missing poses. Use its automatic registration and full-head checks throughout the following steps.

## Steps
1. **Check Existing Roster:** Run [character-consistency-manager](../character-consistency-manager/SKILL.md) to confirm no existing character/base rig can be reused.
2. Expand the recording-based prompt with image-prompt-engineer.
3. Request only assigned views from football-character-designer. Stop before variants for a single still.
4. **Rig & Validate Pivots:** Follow [character-rigging-engineer](../character-rigging-engineer/SKILL.md) to separate transparent PNG/SVG layers, define `rig.json` pivots, and run rotation checks.
5. **Register Identity & License:** Lock `identity.json` in [character-consistency-manager](../character-consistency-manager/SKILL.md) and log asset status in [copyright-and-licence-reviewer](../copyright-and-licence-reviewer/SKILL.md).

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Use football-character-personality and run character with each quoted subject. Compare the two anatomy plates and CRAFT.md. Carry a period-specific asymmetry, neck connection and hand task into prompts and swaps.

## Permanent library
Start with the plan. Register candidates at completion and keep approval explicit. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.
