# End-to-End Production Workflow

## Phase 1 · 25 December 2026

[Creative Direction V3](../style-bibles/CREATIVE_DIRECTION_V3.md) supersedes older creative instructions. [football-meme-intelligence](../.agents/skills/football-meme-intelligence/SKILL.md) owns evidence before story development. [Gap report](CREATIVE_GAP_ANALYSIS.md) and [technical review](PHASE1_V3.md) record the change. No episode authorized. Preserve publication evidence, cut uncertainty, analytics and paused or archived work. Stop pending new scope.


How an original 2D animated football Short moves from idea to verified `1080x1920` export using the studio's skill and workflow pipeline.

## Internal stages governed by AGENTS.md

1. **Stage 0 & 1 — Initialization & Setup** *(Complete)*
   - Workspace structure, shared rules (`AGENTS.md`), `.venv`, `FFmpeg`/`FFprobe`, `yt-dlp`, and skill architecture.
2. **Stage 2 — Reference Analysis & Style Bible**
   - Run `/wf-reference-video-analysis` on primary reference Shorts → build `style-bibles/` + retain the installed HyperFrames engine.
3. **Stage 3 — Research & Episode Selection**
   - Run [football-story-generator](../.agents/skills/football-story-generator/SKILL.md). Use the incident opportunity file and cached comparisons. Present five options and stop for explicit selection before Stage 4 or any asset work.
4. **Stage 4 — Script & Storyboard**
   - Complete the [creative review](../templates/stories/creative.md) in `/wf-story-generation` → `/wf-storyboard-generation` → inspect `storyboard_sheet.png` and verify 0–3s hook.
5. **Stage 5 — Reusable Character & Asset Preparation**
   - Run [story-asset-collector](../.agents/skills/story-asset-collector/SKILL.md) and follow its [package contract](../templates/stories/collection.md). Only a fresh live pass opens Stage 6. Use `/wf-character-creation` **only** for characters/props marked `[NEW ASSET NEEDED]`; reuse existing rigs in `assets/characters/` first.
6. **Stage 6 — Animation, Audio & Draft Edit**
   - Run `/wf-animation-production` → `/wf-audio-and-editing` → follow the [Phase B contract](PHASE_B.md) for shot checks and inspect `renders/direction/draft.mp4` at 540×960 before final rendering.
7. **Stage 7 — Final Render, QA & YouTube Packaging**
   - Run `/wf-video-rendering` (`1080x1920`, `30 FPS`, `H.264`, `AAC`) → `/wf-quality-review` → `/wf-youtube-seo`.
8. **Stage 8 — Post-Release Learning**
   - Once real analytics exist, run `/wf-post-production-learning` to snapshot backups and refine `animation-presets/`, `templates/`, or `SKILL.md` files.

## Story-to-character handoff

Within collection after boarding, invoke [football-character-generator](../.agents/skills/football-character-generator/SKILL.md). Read all scenes, look up identities, research missing subjects, plan required gestures, facial transitions and props, then create only missing keys. Run the plan check, align and register verified images. Review a 5–8 second validation at the hardest beat. Require the story’s actual character assets and a passing visual check before replacing a full episode export.

