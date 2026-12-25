---
name: camera-and-motion-designer
description: >-
  Designs purposeful vertical 9:16 camera framing, pans, punch-in zooms,
  tracking shots, reaction close-ups, and impact shakes while maintaining
  continuity and avoiding dizzying excessive motion.
---

# Camera and Motion Designer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Follow 9:16 safe-zone and camera rules in [CAMERA_AND_COMPOSITION_GUIDE.md](../../../style-bibles/CAMERA_AND_COMPOSITION_GUIDE.md).

## Activation Conditions
- Translating storyboard framing cues into exact camera keyframe transforms for animated scenes.
- Enhancing comedic punchlines or dramatic reveals through composition and timing.

## Required Inputs
- `episodes/<episode-slug>/storyboard.json`
- Animated scene layer dimensions (canonical `1080x1920` canvas or high-res stage)

## Expected Outputs
- Camera keyframe tracks (`pan_x`, `pan_y`, `zoom`, `shake_amp`, easing curve) per shot and reusable camera presets in `animation-presets/`.

## Execution Procedure
1. Verify 9:16 vertical safe zones: keep primary faces/eyes and punchline props in the central 65% vertical band so YouTube Shorts UI overlays never block action.
2. Apply purposeful camera grammar:
   - **Snap Zoom-In (3–5 frames):** comedic shock or awkward silence punchline.
   - **Ball/Runner Tracking Pan:** smooth ease-in-out following shot or sprint.
   - **Impact Shake (0.15–0.3s decaying oscillation):** goalpost hit, heavy tackle, or scream.
   - **Static Lock:** let silent comedic acting breathe without camera drift.
3. Enforce continuity rules (180-degree line, consistent eye-level match on shot/reverse-shot).
4. Strip redundant transitions—prefer clean hard cuts on action over flashy spins/wipes.

## Relevant Tools
- `read_file` — inspect `storyboard.json` and existing camera presets.
- `write_file` — write camera transform specs or FFmpeg/HTML animation camera layers.

## Quality Checks
- Faces and captions remain unclipped across all zoom/shake keyframes.
- No continuous disorienting wobble or unmotivated zooms.
- Hard cuts align cleanly on movement or audio beats.

## Failure Handling
- If a zoom-in exceeds source asset resolution and softens line art, clamp max digital zoom or swap to a closer high-res reaction bust layer.

## Skill Dependencies
- Depends on: `storyboard-director`, `football-animation-director`.
- Feeds into: `short-form-video-editor`, `video-rendering-engineer`.

## Football Animation Example
- **Shot:** `S05` (Goalpost clang).
- **Motion:** Hold static medium shot as ball flies (`0.0–0.8s`), hard cut to extreme close-up on striker's face (`zoom 1.4x`), trigger 6-frame decaying Y-shake (`±18px` → `0px`) right at the `0.85s` metallic *CLANG* SFX.

## Output File Conventions
- `episodes/<episode-slug>/scenes/camera_tracks.json`
- `animation-presets/camera_<type>.json`

## Credit-Saving Instructions
- Store standard camera moves (`snap_punch_zoom`, `post_clang_shake`, `pan_follow_left_to_right`) in `animation-presets/` and parameterize target coordinates instead of rewriting curves per shot.

## Directed production

Own camera, depth and continuity. Stage the contact wide before the close reaction. Log the direction of travel, eyelines and any motivated axis change. Check the configurable guides on a phone-sized frame. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run board with relevant evidence IDs. Inspect the read, hold, occlusion, palette and entry direction before fixing a shot or prompt. Match the chosen story only.
