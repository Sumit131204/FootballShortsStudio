---
name: character-rigging-engineer
description: >-
  Prepares transparent PNG and SVG character assets for 2D animation by
  separating movable body parts, defining joint pivots, organizing expression
  layers, validating alignment, and building reusable character rigs.
---

# Character Rigging Engineer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Follow layer & expression specs in [CHARACTER_DESIGN_V3.md](../../../style-bibles/CHARACTER_DESIGN_V3.md), [CHARACTER_ACTING_V3.md](../../../style-bibles/CHARACTER_ACTING_V3.md), and [ANIMATION_DIRECTION_V3.md](../../../style-bibles/ANIMATION_DIRECTION_V3.md).

## Reference-first characters
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Creative Direction V3
Preserve the full master. Bind feasible limbs as hierarchical chains with pose-specific sockets. Use the hybrid_joint helper for articulated replacement parts. Check occlusion and contact through every substitution. Follow the [studio standard](../../../style-bibles/CREATIVE_DIRECTION_V3.md).

## Activation Conditions
- Converting raw character art (PNG or SVG) into an animatable layered rig.
- Updating joint pivots or adding swappable mouth/eye/arm variants to an existing rig.

## Required Inputs
- Source character artwork (`.png` or `.svg`) and `identity.json`
- Required articulation from `storyboard.json` (head tilt, blink, mouth flaps, arm kick/wave, leg run cycle)

## Expected Outputs
- Layered rig folder under `assets/characters/<char-id>/rig/` containing transparent PNGs or grouped SVG `<g>` layers (`head`, `eyes`, `mouth`, `torso`, `arm_l`, `arm_r`, `leg_l`, `leg_r`, `ball_attach`) plus `rig.json` defining exact `(x, y)` pivot coordinates and z-order.

## Character pipeline

Use football-character-generator alignment metadata. Replace entire illustrated heads or fully cleared regions. Independent features require an empty matching base.

## Execution Procedure
1. Inspect source artwork dimensions and alpha channel. If background is solid color, extract clean alpha matte with Python (`Pillow`/`OpenCV`) and defringe edges.
2. Separate or organize movable parts into individual transparent PNG layers or named SVG groups (`id="head"`, `id="arm_r"`, etc.).
3. Measure and record pixel/SVG rotation pivot coordinates `(pivot_x, pivot_y)` at anatomical joints (neck base, shoulder, elbow, hip, knee, ankle) in `rig.json`.
4. On a cleared modular base only, add matching swappable eye (`open`, `half`, `closed`, `wide`) and mouth (`closed`, `smile`, `open_ah`, `o_shock`, `grit`) sub-layers.
5. Run a quick Python rotation test script (rotating arms/head ±25° around recorded pivots) and inspect output PNG to verify zero seam gaps or floating limbs.
6. Document any parts that cannot be cleanly auto-separated from flat raster images (`RIG_LIMITATIONS`).

## Relevant Tools
- `run_command` (`.venv\Scripts\python.exe` with `Pillow`, `OpenCV`, `NumPy`) — background removal, part cropping, pivot test renders.
- `read_file` — inspect test rotation composite image.
- `write_file` — save `rig.json` and SVG rigs.

## Quality Checks
- All PNG parts have clean RGBA transparency (zero white/checkerboard halos).
- Joint pivots rotate smoothly without tearing or detaching at ±30°.
- Layer naming matches the animation pipeline convention.

## Failure Handling
- If a flat AI-generated PNG has overlapping arms and torso that cannot be cleanly auto-segmented, document the limitation in `rig.json`, paint/patch the occluded torso gap cleanly via `Pillow` or SVG overlay, or request a split-limb turnaround sheet.

## Skill Dependencies
- Depends on: `football-character-designer`, `character-consistency-manager`.
- Feeds into: `football-animation-director`.

## Football Animation Example
- **Input:** `striker_el_rayo` turnaround PNG.
- **Output:** 9 transparent RGBA part PNGs + `rig.json` (`head` pivot `[256, 310]`, `leg_r` hip pivot `[285, 540]`), verified by a 4-frame kick-swing pivot test strip.

## Output File Conventions
- `assets/characters/<char-id>/rig/rig.json`
- `assets/characters/<char-id>/rig/parts/*.png` or `assets/characters/<char-id>/rig/rig.svg`

## Credit-Saving Instructions
- Build rigs once per character and reuse props. Keep face assets identity-specific. Use whole heads on detailed portraits.

## Directed production

Deliver local pivots and per-pose anchor positions on aligned cleared bodies. Check both grips on the ownership switch and record the first free transform on release. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## C.1 acting and contact review

Choose pivots on the actual drawing. Move the hip over a planted sole, keep the grip and prop together, and release only on the specified frame. Compare boot and ball alpha edges before, at and after contact. Check joint masks under load. Record moving passes separately from stationary balls. See [acting choices and motion review](../../../style-bibles/PHASE_E.md) and [timing template](../../../templates/stories/acting.json).

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Use football-character-personality and run character with each quoted subject. Compare the two anatomy plates and CRAFT.md. Carry a period-specific asymmetry, neck connection and hand task into prompts and swaps.

## Permanent library
Use motion metadata, cleared modular sockets and compatible rig IDs. Review each contact and return independently. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.
