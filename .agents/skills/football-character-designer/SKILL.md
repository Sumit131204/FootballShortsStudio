---
name: football-character-designer
description: >-
  Designs original, funny, expressive 2D football caricature characters with
  character sheets, pose sheets, and expression sheets across front, side, and
  three-quarter views while respecting style bibles and generation restrictions.
---

# Football Character Designer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Consult [CHARACTER_DESIGN_V3.md](../../../style-bibles/CHARACTER_DESIGN_V3.md) and [CHARACTER_ACTING_V3.md](../../../style-bibles/CHARACTER_ACTING_V3.md) before designing assets.


## V3 character construction
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Activation Conditions
- Creating a brand-new recurring football character (striker, goalkeeper, referee, manager, pundit) after style bible approval.
- Adding missing pose or expression sheets to an existing character.

## Required Inputs
Standalone still intent or shot contract, selected frame IDs, role, dated appearance evidence and rights. For backgrounds consult BACKGROUND_DESIGN_GUIDE.md.

## Expected Outputs
Save the expanded brief, sources and review. Produce only commissioned views or prompt text.

## Character pipeline

Use football-character-generator for new subjects.

## Execution Procedure
1. Resolve aliases and era through football-character-generator. Inspect the actual frames.
2. Describe the gesture, view, facial read, graphic shapes, colour and isolation in [the prompt](../../../templates/characters/prompts.md). For sets specify light, scale, overscan and depth planes.
3. Use authorized image generation for requested art. Inspect beside source frames at native and phone scale. Register only reviewed, approved assets.

## Relevant Tools
Local frame extraction, authorized search, built-in image generation and scripts/character_library.py.

## Quality Checks
Check contour, colour masses, gesture, likeness without number, clear edges and action-specific overlaps. Document deviations.

## Failure Handling
When generation is unavailable provide the expanded prompt and exact frame paths. No procedural substitute.

## Skill Dependencies
- Depends on: `reference-video-analyst`, `image-prompt-engineer`.
- Feeds into: `character-consistency-manager`, `character-rigging-engineer`.

## Football Animation Example
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Output File Conventions
- `assets/characters/<char-id>/identity.json`
- `assets/characters/<char-id>/turnaround.png` (or `.svg`)
- `assets/expressions/<char-id>/<expr>.png` (or `.svg`)

## Credit-Saving Instructions
Reuse verified research and approved same-identity states. Never recolour an unrelated base.


## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Use football-character-personality and run character with each quoted subject. Compare the two anatomy plates and CRAFT.md. Carry a period-specific asymmetry, neck connection and hand task into prompts and swaps.

## Permanent library
Check the active silhouette, angles, neck and study gaps before a design request. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.
