---
name: ai-credit-optimizer
description: >-
  Minimizes AI credit usage across FootballShortsStudio while preserving
  animation quality by recommending thinking levels, enforcing selective skill
  loading, reusing cached research and assets, preferring local scripts, and
  running incremental renders.
---

# AI Credit Optimizer

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Detailed tables and workflow examples live in [CREDIT_OPTIMIZATION_GUIDE.md](../../../docs/CREDIT_OPTIMIZATION_GUIDE.md). Route style reads selectively via the index in [STYLE_BIBLE.md](../../../style-bibles/STYLE_BIBLE.md) rather than loading all 14 `style-bibles/` files.

## Activation Conditions
- Before starting any major production stage, episode task, or multi-skill workflow.
- When planning which skills, tools, or assets to use for a request.
- When reviewing context size, research freshness, or draft-vs-final render steps.

## Required Inputs
- Requested task/stage goal
- `docs/PRODUCTION_STATE.md` (current stage, active episode, existing assets, decisions made)
- Relevant folder index (`research/`, `assets/`, `animation-presets/`, `templates/`)

## Expected Outputs
- A concise 4-line **Pre-Task Optimization Brief** (never inventing exact credit figures):
  - **Recommended Thinking Level:** `LOW` / `MEDIUM` / `HIGH` (recommendation only; never claim to have changed it programmatically)
  - **Relevant Skills:** minimal list of actual workspace skill names
  - **Parallel Agents Needed?:** `No (single-agent default)` unless strictly justified
  - **Reusable Assets / Research:** cached files, rigs, presets, or scripts to reuse

## Character pipeline

For character work route through football-character-generator. Reuse period research, approved masters, sequences and held keys before generating missing story states.

## Execution Procedure
1. **Classify Thinking Level:** Assign `LOW` (file ops, installs, running scripts, previews, FFmpeg/FFprobe, basic metadata), `MEDIUM` (trends, competitors, brainstorming, consistency, prompts, SFX, SEO, QA, moderate debugging, skill updates), or `HIGH` (reference analysis, style bible, complex stories/storyboards, engine choice, rigging architecture, complex animation, hard debugging). Avoid Extra High unless `HIGH` failed.
2. **Select Minimal Skills:** Read skill descriptions only; load full `SKILL.md` files strictly for the 1–3 needed skills. Never load the entire skill catalogue for one task.
3. **Check Research Cache:** Inspect `research/football-news/` and `research/competitors/` before searching. Reuse unchanged reference analyses and recent briefs; refresh time-sensitive live football news before new episodes.
4. **Enforce Asset Reuse:** Inspect `assets/`, `animation-presets/`, and `templates/` first. Reuse or tweak existing rigs, poses, expressions, backgrounds, props, SFX, music, and camera moves before generating new ones.
5. **Prefer Local Deterministic Tools:** Delegate resizing, contact sheets, frame extraction, audio normalization, validation, conversion, and rendering to `.venv\Scripts\python.exe`, `FFmpeg`, `FFprobe`, and `scripts/`.
6. **Run Incremental Production:** Draft at `720x1280` first, patch only affected scenes on feedback, preserve approved scenes/rigs, and render `1080x1920` final master only after draft QA passes.
7. **Keep Context Lean:** Update `docs/PRODUCTION_STATE.md` with concise resume state so future sessions skip rereading the whole workspace.

## Relevant Tools
- `read_file` — targeted reads of `docs/PRODUCTION_STATE.md` and relevant manifests only.
- `run_command` — local Python/FFmpeg/FFprobe scripts instead of AI reasoning for deterministic work.
- `edit_file` — concise updates to `docs/PRODUCTION_STATE.md`.

## Quality Checks
- Pre-task brief cites only existing workspace skill names.
- Never fabricates exact token/credit consumption numbers.
- Never claims to programmatically toggle Antigravity thinking levels.
- Zero paid services or unnecessary parallel agents introduced.

## Failure Handling
- If a `LOW`-tier task hits an unexpected bug or design ambiguity, escalate the recommendation to `MEDIUM` (or `HIGH` for architectural/rigging blockers) rather than looping blindly.
- If cached football news is older than the target match/transfer window, mark it stale and refresh via `football-news-researcher`.

## Skill Dependencies
- Integrates with: `football-production-orchestrator` and all `wf-*` workflow skills.
- Coordinates reuse checks with: `character-consistency-manager`, `football-news-researcher`, `reference-video-analyst`, `video-rendering-engineer`.

## Football Animation Example
- **Task:** *"Render final 1080x1920 Short after fixing audio volume on Episode 1."*
- **Optimization Brief:**
  - **Recommended Thinking Level:** `LOW`
  - **Relevant Skills:** `video-rendering-engineer`, `video-quality-reviewer`
  - **Parallel Agents Needed?:** `No (single-agent default)`
  - **Reusable Assets / Research:** Reuse existing rendered scene clips and `episodes/ep01/edit_timeline.json`; re-run only FFmpeg audio normalize + mux + `ffprobe`.

## Output File Conventions
- Inline concise Pre-Task Optimization Brief before major tasks.
- Persistent resume state in `docs/PRODUCTION_STATE.md`.
- Reference guide in `docs/CREDIT_OPTIMIZATION_GUIDE.md`.

## Credit-Saving Instructions
- Emit the 4-line brief concisely without restating full rulebooks or reloading unchanged `SKILL.md` files.
- Keep `docs/PRODUCTION_STATE.md` compact so every new session resumes in one read.
