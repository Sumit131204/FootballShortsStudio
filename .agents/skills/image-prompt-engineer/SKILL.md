---
name: image-prompt-engineer
description: >-
  Crafts structured, consistent prompts for 2D football characters, expressions,
  poses, backgrounds, and props specifying framing, lighting, palettes, and
  transparent/layered asset requirements adapted for free tools.
---

# Image Prompt Engineer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Pull visual rules only from [CHARACTER_DESIGN_V3.md](../../../style-bibles/CHARACTER_DESIGN_V3.md) or [BACKGROUND_DESIGN_GUIDE.md](../../../style-bibles/BACKGROUND_DESIGN_GUIDE.md) as needed.

## V3 character construction
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Creative Direction V3
For environments use the V3 staging guide. Write the action and occlusion brief before the palette. Describe hand-inked perspective, light direction, scale anchors, separated planes and reveal clearance. Follow the [studio standard](../../../style-bibles/CREATIVE_DIRECTION_V3.md).

## Activation Conditions
- New character, expression, prop, or background cannot be built from existing assets and requires image generation.

## Required Inputs
Standalone still intent or shot contract, selected frame IDs, role, dated appearance evidence and rights. For backgrounds consult BACKGROUND_DESIGN_GUIDE.md.

## Expected Outputs
Save the expanded brief, sources and review. Produce only commissioned views or prompt text.

## Character pipeline

Use football-character-generator and templates/characters/prompts.md for A/B/C references and adjacent keys. Never put new eyes or lips on an intact face.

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
- Depends on: `reference-video-analyst`, `character-consistency-manager`.
- Feeds into: `football-character-designer`, `character-rigging-engineer`.

## Football Animation Example
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Output File Conventions
- `assets/characters/<char-id>/prompts.md` or `assets/backgrounds/<bg-id>_prompt.md`

## Credit-Saving Instructions
Reuse verified research and approved same-identity states. Never recolour an unrelated base.


## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run board with relevant evidence IDs. Inspect the read, hold, occlusion, palette and entry direction before fixing a shot or prompt. Match the chosen story only.
