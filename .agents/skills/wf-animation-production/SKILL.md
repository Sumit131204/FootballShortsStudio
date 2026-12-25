---
name: wf-animation-production
description: >-
  Workflow for animating storyboarded 2D football scenes with character acting,
  camera motion, and reusable motion presets. Trigger via /wf-animation-production
  or natural language.
---

# Workflow: Animation Production

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

## Steps
1. **Verify Rigs & Storyboard:** Load `episodes/<slug>/storyboard.json` and check required rigs and presets in `animation-presets/`.
2. **Animate Character Acting:** Follow [football-animation-director](../football-animation-director/SKILL.md) to animate anticipation, squash-and-stretch, kicks, dives, expressions, and secondary motion at 30 FPS.
3. **Apply Camera & Motion:** Follow [camera-and-motion-designer](../camera-and-motion-designer/SKILL.md) for safe framing. Start locked. Justify any move by what it reveals.
4. **Save Reusable Presets:** Store generalized motion/camera curves in `animation-presets/`.
5. **Quick Visual Spot-Check:** Render keyframe strips/draft frames to verify acting before full edit assembly.

## Directed production

Start from the live manifest. Translate Phase A reaction and pause into keyed frames. Check layout, hardest interaction and expression at shot resolution before episode assembly. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run motion with the relevant study ID. Justify latency from new information. Check foot or hand contact across release and inspect held drawings before adding camera movement.

## Permanent library
Read the reuse report and motion markers before allocating replacement drawings. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.
