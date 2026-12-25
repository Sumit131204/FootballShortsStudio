# AI Credit Optimization Guide

Practical resource-efficiency handbook for `FootballShortsStudio`. Complements [AGENTS.md](../AGENTS.md) and the [ai-credit-optimizer](../.agents/skills/ai-credit-optimizer/SKILL.md) skill.

> **Note:** Thinking levels are **recommendations** for your Antigravity model selector. The agent cannot change thinking levels programmatically and never invents exact AI credit consumption figures.

## 1. Thinking Level Classification

| Level | When to Use |
| --- | --- |
| **LOW** | File/folder management, dependency installs, version checks, asset organization, running existing scripts, basic news retrieval, executing existing animation presets, preview/final rendering, FFmpeg/FFprobe operations, minor edits, basic metadata generation. |
| **MEDIUM** | Football trend analysis, competitor Shorts analysis, story brainstorming, character consistency review, image prompt engineering, sound design, SEO research, video quality review, moderate debugging, updating reusable skills, post-production learning. |
| **HIGH** | Detailed reference video analysis, style bible creation, complex story development, detailed storyboard planning, animation engine selection, character rigging architecture, complex character animation, difficult technical debugging, major creative decisions. |

- **Extra High:** Avoid unless `HIGH` has failed to resolve a genuinely complex problem.

## 2. Selective Skill Activation

- Never load all **42 skill entries** (30 specialized + 12 workflow) for one task.
- Match task intent against skill **descriptions** first; read full `SKILL.md` bodies only for the 1–3 relevant skills.
- Skip rereading unchanged docs (`AGENTS.md`, `TOOLS_CATALOG.md`, style bibles already summarized in state).
- Keep single-agent execution as default; spawn subagents only when strictly needed (`image-generator` / `browser`).

### Recommended Skill Subsets

| Task | Relevant Skills |
| --- | --- |
| Football news research | `football-news-researcher`, `football-trend-analyst`, `football-fact-checker` |
| Comedy story generation | `football-comedy-writer`, `viral-opportunity-strategist`, `audience-retention-analyst` |
| Character generation | `football-character-generator`, `football-character-designer`, `character-consistency-manager`, `image-prompt-engineer` |
| Final rendering | `video-rendering-engineer`, `video-quality-reviewer` |

## 3. Research Caching Strategy

Store dated research inside `research/football-news/` and `research/competitors/` with:

- **Research topic**
- **Source URLs**
- **Retrieval date**
- **Publication date**
- **Verified findings** (rumors clearly separated)
- **Refresh requirements** (e.g., `Refresh after matchday` vs. `Evergreen / Static`)

Rules:
- Reuse recent cached research when the event window has not changed.
- Refresh time-sensitive football news (injuries, transfers, latest scores) before scripting new episodes.
- Never re-analyze unchanged local reference videos in `references/videos/` once their `style-bibles/*_analysis.md` report exists.

## 4. Asset Reuse Policy

Before creating any new asset (`character`, `pose`, `expression`, `background`, `prop`, `rig`, `animation preset`, `camera move`, `SFX`, `music`, `scene template`):

1. Inspect the existing manifest (`assets/characters/CHARACTER_REGISTRY.md`, `assets/`, `animation-presets/`, `templates/`).
2. Check if an approved item already fits.
3. Reuse existing assets directly whenever possible.
4. Generate **only** missing assets.
5. Reuse only approved reference-first states of the same subject and period. Keep all legacy designs out of character prompts.

## 5. Local Processing Priority

Use deterministic local scripts and free CLI tools instead of AI reasoning:

| Operation | Local Tool |
| --- | --- |
| Video conversion, scaling, rendering | `FFmpeg` (`libx264`, `aac`, `+faststart`) |
| Technical stream verification | `FFprobe` |
| Audio normalization & silence detection | `FFmpeg` (`loudnorm`, `volumedetect`, `silencedetect`) |
| Frame extraction & contact sheets | `FFmpeg` (`fps`, `tile`) or Python `Pillow` / `OpenCV` |
| Image resizing & alpha masking | `.venv\Scripts\python.exe` (`Pillow`, `OpenCV`, `NumPy`) |
| Architecture & file validation | `scripts/validate_studio_architecture.py` |

## 6. Incremental Video Production

- Render fast `720x1280` draft previews before committing to `1080x1920` final masters.
- On QA feedback, re-render **only** the affected scene(s) and re-concat—preserve passed scenes.
- Never regenerate approved character rigs/assets unless explicitly flagged off-model.
- Cache reusable animation presets and working FFmpeg/Python scripts.
- Render final `1080x1920` master only after draft QA passes.

## 7. Context Management Strategy

Keep [PRODUCTION_STATE.md](PRODUCTION_STATE.md) concise with these fields so new sessions resume in one read:

- Current production stage
- Completed tasks
- Active episode
- Relevant files
- Existing reusable assets
- Decisions already made
- Outstanding issues
- Next recommended action

Never discard important production history—archive completed milestones into `backups/` or dated research notes while keeping active state lean.

## 8. Examples of Optimized Production Workflows

1. **Weekly News Check:** `LOW`–`MEDIUM` → load only `football-news-researcher`, `football-trend-analyst`, `football-fact-checker` → check `research/football-news/` cache first → save one dated brief.
2. **Episode 1 Audio Fix:** `LOW` → load `video-rendering-engineer`, `video-quality-reviewer` → reuse existing video frames/scenes → run local `FFmpeg` normalize/mux + `FFprobe` check.
3. **New Character Variant:** `MEDIUM` → load `character-consistency-manager`, `image-prompt-engineer`, `football-character-designer` → tweak kit color or add expression layer instead of regenerating full turnaround.
4. **Reference Analysis (Future Stage):** `HIGH` → load `reference-video-analyst` → run `FFmpeg` frame/contact-sheet script locally first → inspect one compact contact sheet instead of 30+ individual PNGs.


## Creative development

LOW for retrieval and formatting, MEDIUM for hook comparisons, comedy and routine revisions, HIGH for broad comparisons and complex rewrites. One agent, cache by video ID, refresh only volatile evidence. Use [one worksheet](../templates/stories/creative.md) after selection, at most two ordinary revisions, zero media generation during writing.
