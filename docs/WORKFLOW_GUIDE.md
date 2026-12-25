# Workflow Guide

## Phase 1 · 25 December 2026

[Creative Direction V3](../style-bibles/CREATIVE_DIRECTION_V3.md) supersedes older creative instructions. [football-meme-intelligence](../.agents/skills/football-meme-intelligence/SKILL.md) owns evidence before story development. [Gap report](CREATIVE_GAP_ANALYSIS.md) and [technical review](PHASE1_V3.md) record the change. No episode authorized. Preserve publication evidence, cut uncertainty, analytics and paused or archived work. Stop pending new scope.


In the installed Antigravity version, legacy `.agents/workflows/*.md` files are deprecated; workflows live in `.agents/skills/wf-*/SKILL.md`, which enables **native `/<name>` slash command shortcuts** as well as natural-language activation.

In Codex, use the skill picker or ask for the workflow by its `wf-*` skill name. Codex loads the same workspace skill files. The slash shortcuts in the table are for Antigravity.

> **Pre-Task Credit Check:** Before starting any major workflow below, run the concise 4-line brief from `ai-credit-optimizer` (recommended thinking level, minimal skills, parallel agents `No`, reusable cached research/assets). See [CREDIT_OPTIMIZATION_GUIDE.md](CREDIT_OPTIMIZATION_GUIDE.md).

## Available Workflows (12)

| Workflow | Slash Shortcut | Natural-Language Trigger Example | Skills Invoked |
| --- | --- | --- | --- |
| Football News Research | `/wf-football-news-research` | "Run the football news research workflow for this week" | `football-news-researcher` → `football-trend-analyst` → `football-fact-checker` → `viral-opportunity-strategist` |
| Competitor Analysis | `/wf-competitor-analysis` | "Run competitor analysis on football animation Shorts" | `competitor-shorts-analyst` → `viral-opportunity-strategist` |
| Story Choice | `/football-story-generator` | "Five realistic football parodies" | Research → five options → wait for choice |
| Selected Story Generation | `/wf-story-generation` | "Run story generation for a 30s comedy Short" | `character-consistency-manager` → writer skill → `football-fact-checker` → `audience-retention-analyst` → [direction and finalization](../templates/stories/creative.md) |
| Reference Video Analysis | `/wf-reference-video-analysis` | "Analyze the approved reference Shorts" | `reference-video-analyst` |
| Character Creation | `/wf-character-creation` | "Create and rig a new goalkeeper character" | `character-consistency-manager` → `image-prompt-engineer` → `football-character-designer` → `character-rigging-engineer` → `copyright-and-licence-reviewer` |
| Storyboard Generation | `/wf-storyboard-generation` | "Generate storyboard and contact sheet for episode 1" | `character-consistency-manager` → `storyboard-director` → `audience-retention-analyst` |
| Animation Production | `/wf-animation-production` | "Animate scenes for episode 1" | `football-animation-director` → `camera-and-motion-designer` |
| Audio and Editing | `/wf-audio-and-editing` | "Mix audio and cut draft for episode 1" | `copyright-and-licence-reviewer` → `football-audio-designer` → `short-form-video-editor` → `video-rendering-engineer` → `audience-retention-analyst` |
| Video Rendering | `/wf-video-rendering` | "Render final 1080x1920 MP4 for episode 1" | `video-rendering-engineer` |
| YouTube SEO | `/wf-youtube-seo` | "Generate cover frame and YouTube SEO for episode 1" | `cover-frame-designer` → `football-fact-checker` → `copyright-and-licence-reviewer` → `youtube-shorts-seo-specialist` |
| Quality Review | `/wf-quality-review` | "Run full QA review on episode 1" | `video-quality-reviewer` → `character-consistency-manager` → `football-fact-checker` → `copyright-and-licence-reviewer` → `audience-retention-analyst` |
| Post-Production Learning | `/wf-post-production-learning` | "Analyze episode 1 YouTube analytics and update studio skills" | `channel-performance-analyst` → `football-production-orchestrator` |
