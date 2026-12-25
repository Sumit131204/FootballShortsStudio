---
name: wf-youtube-seo
description: >-
  Workflow for generating YouTube Shorts cover frames, titles, descriptions,
  hashtags, tags, and pinned comments after verifying facts and licenses.
  Trigger via /wf-youtube-seo or natural language.
---

# Workflow: YouTube SEO

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

## Steps
1. **Select Cover Frame:** Follow [cover-frame-designer](../cover-frame-designer/SKILL.md) to extract and inspect peak expression frames from `exports/<episode-slug>.mp4`.
2. **Verify Metadata Claims & Attributions:** Confirm parody disclaimers and required CC-BY attributions via [football-fact-checker](../football-fact-checker/SKILL.md) and [copyright-and-licence-reviewer](../copyright-and-licence-reviewer/SKILL.md).
3. **Draft Upload Metadata:** Follow [youtube-shorts-seo-specialist](../youtube-shorts-seo-specialist/SKILL.md) to produce `episodes/<episode-slug>/seo.md` (5 mobile-safe titles, description, 3–5 hashtags, tags, pinned comment).
4. **Update State:** Record actual controller verdict in `docs/PRODUCTION_STATE.md`.

## Phase C

For a final publishing package use [Phase C](../../../docs/PHASE_C.md). Run the final controller with completed metadata. Index only PASS packages. Leave upload to the user.
