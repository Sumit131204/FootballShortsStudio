---
name: wf-video-rendering
description: >-
  Workflow for local 1080x1920 30 FPS H.264/AAC final rendering and FFprobe
  stream verification optimized for Windows (RTX 3050, 16 GB RAM). Trigger via
  /wf-video-rendering or natural language.
---

# Workflow: Video Rendering

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

## Steps
1. **Pre-Render Check:** Confirm `animation_plan.json`, `premix.wav`, and `E:\` disk space are ready.
2. **Local Render:** Follow [video-rendering-engineer](../video-rendering-engineer/SKILL.md) to render `exports/<episode-slug>.mp4` (`1080x1920`, `30 FPS`, `libx264`, `yuv420p`, `aac`, `+faststart`) in memory-safe chunks/pipes.
3. **Verify Output Streams:** Run `ffprobe` and `volumedetect` checks; confirm zero A/V drift or clipping.
4. **Update State:** Record verified export path in `docs/PRODUCTION_STATE.md`.

## Directed production

Use the shared timeline and current review stamp. Rebuild affected shots while editing. Full portrait output requires a clean reviewed draft and a fresh collector pass. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.
