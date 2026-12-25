---
name: football-animation-director
description: >-
  Produces expressive 2D football character animations (running, kicking,
  diving, celebrating, crying, reacting) using anticipation, squash-and-stretch,
  and reusable presets rather than static slideshow motion.
---

# Football Animation Director

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Follow movement and preset rules in [ANIMATION_DIRECTION_V3.md](../../../style-bibles/ANIMATION_DIRECTION_V3.md) and [TECHNICAL_PIPELINE.md](../../../style-bibles/TECHNICAL_PIPELINE.md).

For selected episodes require a fresh passing [asset check](../../../templates/stories/collection.md) and use its manifest bindings. Isolated validation shots may run before the gate. Never fill missing slots with generic art.

## Reference-first characters
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Creative Direction V3
Build the hybrid performance with scripts/direction.py and sprite_tracks.py. Use joint chains for arcs and replacement drawings for view or shape changes. Check passing poses, delayed responses, planted feet, anticipation and settle. Motivate holds, reaction cuts and depth moves. Reject rigid slide-only acting. Follow the [studio standard](../../../style-bibles/CREATIVE_DIRECTION_V3.md).

## Activation Conditions
- Animating approved scenes from `storyboard.json` using rigged characters, props, and backgrounds.
- Creating or updating reusable motion presets in `animation-presets/`.

## Required Inputs
- `episodes/<episode-slug>/storyboard.json`
- Character rigs from `assets/characters/<char-id>/rig/`
- Reusable presets in `animation-presets/` and active style bible

## Expected Outputs
- Animated scene files/renders in `episodes/<episode-slug>/renders/` and updated reusable curves/cycles in `animation-presets/`.

## Character pipeline

Read football-character-generator tracks from the scene plan. Use scripts/sprite_tracks.py for discrete full replacements and coordinate contact, camera and secondary motion. No generic overlays.

## Execution Procedure
1. Check `animation-presets/` for existing cycles (`run_cycle`, `kick_windup`, `head_bob_talk`, `shock_pop`, `goal_slide`).
2. Animate each shot with classical 2D principles:
   - **Anticipation:** e.g., backswing before a kick or crouch before a jump.
   - **Squash & Stretch:** subtle volume-preserving scale on ball impact, jump take-off, and comedic shock pops.
   - **Follow-Through & Overlap:** jersey/hair lag, secondary arm sway, ball spin and arc easing.
   - **Snappy Hold Frames:** hold comedic reaction peaks for 0.3–0.6s with subtle micro-shake or eye twitch.
3. Synchronize mouth swaps, blinks, and impact frames to exact storyboard timestamps (`30 FPS`).
4. Save newly generalized motion curves/keyframes into `animation-presets/` for future episodes.

## Relevant Tools
- `read_file` — inspect `storyboard.json`, `rig.json`, and `animation-presets/`.
- `write_file` — author HTML/CSS/SVG/HyperFrames timelines or Python frame-compositing animation scripts.
- `run_command` — execute local frame/preview render and inspect contact sheets.

## Quality Checks
- Zero static-image Ken Burns slideshow feel; characters exhibit limb, head, face, and secondary motion.
- Ball physics follow believable arcs/spin (or deliberate comedic cartoon physics).
- No floating feet, broken joint pivots, or skipped keyframes at 30 FPS.

## Failure Handling
- If a complex full-body cycle (e.g., bicycle kick) breaks a simple 2D rig, use dynamic pose-to-pose smear/impact frames (3-pose breakdown + motion blur line) rather than stiff joint rotation.

## Skill Dependencies
- Depends on: `storyboard-director`, `character-rigging-engineer`, `reference-video-analyst`.
- Feeds into: `camera-and-motion-designer`, `short-form-video-editor`, `video-quality-reviewer`.

## Football Animation Example
- **Shot:** `S03` (2.5s penalty kick reaction).
- **Execution:** `0.0–0.4s` squash crouch anticipation (`scaleY: 0.88, scaleX: 1.12`), `0.4–0.6s` snap leg swing + football stretch (`1.25x` along velocity vector), `0.6–1.4s` keeper dives flat with outstretched gloves while striker freezes in wide-eyed jaw-drop expression swap.

## Output File Conventions
- Scene timelines: `episodes/<episode-slug>/scenes/S01.*`
- Presets: `animation-presets/<preset-name>.json`

## Credit-Saving Instructions
- Render single low-res keyframe poses or 10 FPS draft strips first to verify acting before rendering full 30 FPS sequences.

## Directed production

Own the performance rows and five action keys. Block intent and eye target, lock support contacts, key the reaction, then offset secondary motion. Hold still when the beat needs it. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## C.1 acting and contact review

Motivate every change from a prior state. Time eyes, breath, weight transfer, anticipation, contact, delayed follow-through and a readable rest as one intention. Let the listener process the event. Review the strongest pose against the audible attack, then check the quiet recovery. See [acting choices and motion review](../../../style-bibles/PHASE_E.md) and [timing template](../../../templates/stories/acting.json).

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run motion with the relevant study ID. Justify latency from new information. Check foot or hand contact across release and inspect held drawings before adding camera movement.

## Permanent library
Use compatible registered motions and independent actor schedules. Require provenance and fresh live readiness. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.
