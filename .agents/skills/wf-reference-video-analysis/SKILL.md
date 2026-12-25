---
name: wf-reference-video-analysis
description: >-
  Workflow for inspecting authorized reference Shorts with FFmpeg/FFprobe,
  building contact sheets, and creating reusable style bibles. Trigger via
  /wf-reference-video-analysis or natural language.
---

# Workflow: Reference Video Analysis

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets.

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode only after explicit user authorization for the target references.

## Steps
1. Use [primary studies](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) and [football-meme-intelligence](../football-meme-intelligence/SKILL.md) to separate facts from interpretations. **Verify Authorization & Local Media:** Confirm target URLs/files in `docs/REFERENCE_LINKS.md` or `references/videos/` are approved.
2. **Extract & Measure:** Follow [reference-video-analyst](../reference-video-analyst/SKILL.md) to run `ffprobe`, extract keyframes/contact sheets into `references/images/`, and inspect audio dynamics.
3. **Synthesize Style Bible:** Document measured findings separately from subjective observations in `style-bibles/`.
4. **Recommend Pipeline:** Note implications for character proportions, camera rhythm, and local rendering engine selection.
5. **Update State:** Update `docs/PRODUCTION_STATE.md` and await user sign-off on the style bible.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Use football-reference-intelligence for creative-v3. Run scripts/reference_index.py before analysis. Review pending IDs only and preserve earlier evidence.
