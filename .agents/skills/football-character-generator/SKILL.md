---
name: football-character-generator
description: Creates, researches, registers and reuses football caricatures from inspected recording frames. Use for named or original football personalities, period kits, facial expressions, gaze, blinks, speaking, poses, actions, transitions and entire story or storyboard asset packages. Includes single requests like "create Neymar", "Ronaldo in 2008", "make Bruno shocked" and "all reactions for this story". Skip for news-only queries or export-only changes.
---

# Football character generator

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.


## V3 character construction
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

Keep the permanent identity ID. Create a new design version only when needed. Research missing identities online automatically. Inspect likeness without the number. For standalone work record still intent and stop at the requested review. Require supplied material for public-figure animation and a shot contract for episode work.

## Purpose
Coordinate the existing specialists from a person or story to a registered master, aligned sprites and a HyperFrames handoff. Follow [studio rules](../../../AGENTS.md) and the [consistency guide](../../../style-bibles/CHARACTER_CONSISTENCY_GUIDE.md).

For new story options or numbered selections, defer to [football-story-generator](../football-story-generator/SKILL.md). Never auto-select or start production on an unselected batch.

## Activation Conditions
Trigger on character design, casting, missing artwork, expression changes, emotional transitions or story-driven animation. Accept any football role, nationality, era or original supporting character.

## Required Inputs
A name with available context, an existing character, or the whole story/storyboard. Infer role, team, appearance date and action from the request. Use [recording guide](../../../style-bibles/CHARACTER_DESIGN_V3.md) and inspect source frames for B. Inspect the registry first.

## Expected Outputs
An appearance cache, identity and verified files for each new design. For stories, produce asset_plan.json, ordered sprite sequences, contact sheets and a render review. Mark unresolved requirements explicitly.

## Execution Procedure
1. Invoke ai-credit-optimizer. For a story read every scene before commissioning any art. Extract the cast, relationships, action, emotion, gaze, timing and props. For simple requests work only on the named subject or requested change.
2. Run the [research and generation workflow](references/workflow.md). Resolve existing aliases and periods. Automatically research missing identities. Use the [prompt templates](../../../templates/characters/prompts.md) with A for permitted identity sources, B for style, C for the same approved character.
3. Use storyboard-director to populate the [scene template](../../../templates/characters/scene.json). Compare each required state with actual files. Generate only missing keys. Use whole-head replacements and matched action poses.
4. Align, inspect, score and register via [the library commands](references/workflow.md). For selected episodes return verified paths, prompts and gaps to the calling asset collector. Only hand off complete episodes after its readiness gate. For an animation request, render the hardest short reaction first, check it, then proceed to the scoped render when ready.

## Relevant Tools
Use authorized search and image inspection, ImageGen, [character_library.py](../../../scripts/character_library.py), [sprite_tracks.py](../../../scripts/sprite_tracks.py), local HyperFrames, FFmpeg and FFprobe.

## Quality Checks
Use [the six-part assessment](../../../style-bibles/CHARACTER_CONSISTENCY_GUIDE.md). A standalone still gets a descriptive review only. Check actual sheets, transition frames, prop contacts, layer order, crop and the rendered face at phone size. Never place generic facial features on detailed art.

## Failure Handling
Keep uncertain identity, rights, unavailable generation and failed QA separate. Record the precise missing file, usable prompt and next action. Continue unaffected work. Preserve approved files. For public-figure animation require relevant user-supplied source material. Web research can inform standalone stills. Keep missing animation slots explicitly pending.

## Skill Dependencies
Use football-production-orchestrator for scope, character-consistency-manager for reuse, football-character-designer and image-prompt-engineer for new art, character-rigging-engineer for pivots, storyboard-director for shot requirements, football-animation-director for motion, video-quality-reviewer for rendered checks and ai-credit-optimizer for cost control.

## Football Animation Example
For a historical player resolve the season before drawing. For a cast list resolve each identity independently.

## Output File Conventions
Use assets/characters/<id>/identity.json, master/front.png, originals/, aligned-sprites/, poses/, rig/rig.json and previews/. Keep episode timing under episodes/<slug>/. Follow [project templates](../../../templates/characters/identity.json).

## Credit-Saving Instructions
Reuse approved art, adjacent states and dated cache entries. Hold drawings across frames. Limit corrections to diagnosed failures. Avoid paid services and duplicate full sheets.

## Directed production

Supply aligned headless plates and discrete complete heads or integrated whole poses. Bind gaze, blink and speech pauses in the existing sequence clock. No generated facial overlays. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## C.1 acting and contact review

Select only expressions needed by the story. For each, record the trigger, what the character understands, baseline asymmetry, intensity, whole head or pose and hold. Compare aligned eye and neck landmarks before adding a passing drawing. Keep motivated uneven features. Do not populate the roster just to cover the vocabulary. See [acting choices and motion review](../../../style-bibles/PHASE_E.md) and [timing template](../../../templates/stories/acting.json).

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Use football-character-personality and run character with each quoted subject. Compare the two anatomy plates and CRAFT.md. Carry a period-specific asymmetry, neck connection and hand task into prompts and swaps.

## Permanent library
Check before any generation. Ingest each source, original and processed variant at completion, then record separate visual and rights review. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.

## Story availability memory
When generation is confirmed unavailable and no usable version exists, record the permanent ID, name, aliases, date, reason and evidence in [live exclusions](../../../stories/unavailable_characters.json). Apply [the recovery rules](../../../templates/stories/editorial.md#character-availability) on success. Keep this separate from animation clearance.
