---
name: football-production-orchestrator
description: >-
  Coordinates end-to-end 2D football Shorts production in single-agent mode—selecting
  only necessary skills per stage, tracking state in PRODUCTION_STATE.md,
  reusing assets, backing up milestones, and enforcing budget and stage gates.
---

# Football Production Orchestrator

Use the [seven-step tracker](../shorts-production-tracker/SKILL.md) for stage order, evidence and stopping points on every new Short and resume.

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Route tasks through [STYLE_BIBLE.md](../../../style-bibles/STYLE_BIBLE.md) so each skill loads only its mapped style guide.

For new story options or numbered selections, defer to [football-story-generator](../football-story-generator/SKILL.md). Never auto-select or start production on an unselected batch.

## Activation Conditions
- Managing multi-step episode production, stage transitions, studio maintenance, or post-production skill updates.
- Default entry point when user gives a high-level studio goal ("make episode 1", "run weekly research", "audit readiness").

## Required Inputs
- `docs/PRODUCTION_STATE.md` and `docs/PROJECT_GOALS.md`
- User instruction / stage goal

## Expected Outputs
- Sequenced execution of the minimal required skills, updated `docs/PRODUCTION_STATE.md`, milestone backups in `backups/`, and clear stage gate reports.

## Character pipeline

After selection, wf-story-generation creative review and storyboarding, run [story-asset-collector](../story-asset-collector/SKILL.md) for all scene materials. It coordinates football-character-generator. Require a fresh successful readiness check before episode animation. Gate full renders on the hardest reaction test and required files.

## Execution Procedure
1. Read `docs/PRODUCTION_STATE.md` to confirm current stage, completed deliverables, and stage-gate boundaries.
2. Consult `ai-credit-optimizer` and output a concise 4-line pre-task brief before major tasks: recommended thinking level (`LOW`/`MEDIUM`/`HIGH`, recommendation only), minimal relevant skills, parallel agents needed (`No` by default), and reusable assets/research.
3. Select **only** the minimal subset of specialized skills needed for the current task—never load the entire skill catalogue unnecessarily.
3. Execute stages sequentially in single-agent mode:
   - **Research** → `football-news-researcher`, `football-trend-analyst`, `competitor-shorts-analyst`, `viral-opportunity-strategist`
   - **Reference & Style** → `reference-video-analyst`
   - **Creative** → `wf-story-generation` through creative finalization → `storyboard-director`
   - **Visual assets** → story-asset-collector for environments, props and inventory
   - **Sound** → football-sound-finder and football-audio-designer for timed cues and rights
   - **Characters** → football-character-generator and character-consistency-manager for charts and acting tests, then live asset validation
   - **Assembly** → football-animation-director, camera-and-motion-designer, football-audio-designer and short-form-video-editor for the synced draft
   - **Draft review** → wf-quality-review and Phase C draft decision
   - **Final render** → video-rendering-engineer after draft PASS, then final package checks
   - **QA & Release** → `copyright-and-licence-reviewer`, `audience-retention-analyst`, `video-quality-reviewer`, `cover-frame-designer`, `youtube-shorts-seo-specialist`
   - **Post-Release** → `channel-performance-analyst`
4. Verify asset reuse (`assets/`, `animation-presets/`, `templates/`) before creating any new asset.
5. Before modifying reusable skills or overwriting major episode milestones, snapshot a lightweight backup under `backups/`.
6. Follow AGENTS.md for scope and mandatory approvals. Continue routine internal stages autonomously.
7. For news-led episodes, refresh the event with football-news-researcher, then have football-fact-checker check the sequence, result and interview context against dated primary and independent reports. Document unavailable footage. Keep verified statements separate from fictional dialogue.
8. Choose an original comic, emotional or dramatic premise. Storyboard the setup, escalation and payoff so they read on mute. Maintain recognizable, consistent identities from authorized references with the character workflow. Animate gaze, brows, mouth, independent joints and reaction holds with motivated cuts.
9. Use relevant original or licensed music and effects. Record source, author, rights and cue times. Research current titles and hashtags using the SEO and competitor skills. Report only observed public metrics.
10. Before release inspect the actual preview and final video, including contact frames, transitions, sync, playback, loudness and FFprobe output. Record limitations in episode QA. Keep stand-in renders labelled as drafts.

## Relevant Tools
- `read_file` / `write_file` / `edit_file` — manage `docs/PRODUCTION_STATE.md` and episode manifests.
- `run_command` — create milestone backups in `backups/`, verify file structure, run local scripts.

## Quality Checks
- `docs/PRODUCTION_STATE.md` stays accurate after every milestone.
- Zero paid services activated; zero unapproved stage jumps.
- Single-agent execution maintained unless explicitly overridden.

## Failure Handling
- When a downstream skill reports a failure (e.g., `video-quality-reviewer` fails audio sync), automatically loop back to the exact upstream skill to fix and re-verify before escalating to the user.

## Skill Dependencies
- Coordinates all 25 specialized skills across Departments 1–5.

## Football Animation Example
- **Goal:** User approves starting Episode 1 (`ep01_penalty_rps`).
- **Orchestration:** After selection runs `wf-story-generation` → `storyboard-director` → `story-asset-collector` (finds both rigs exist!) → skips character generation (saves credits) → runs animation, audio, draft render, QA, and final `1080x1920` export.

## Output File Conventions
- State: `docs/PRODUCTION_STATE.md`
- Backups: `backups/YYYY-MM-DD_<milestone>/`

## Credit-Saving Instructions
- Never load full `SKILL.md` files for departments not used in the current step; invoke skills strictly on demand and reuse cached templates/assets.

## Directed production

After fresh readiness, route one directed timeline through animation, camera, sound, editing, shot review and clean draft QA. Keep the user selection gate and resume the current stage. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## Phase C

Resume using [Phase C](../../../docs/PHASE_C.md) and docs/AGENT_HANDOFF.md. Use the draft controller before final rendering, then prepare the package and run its final controller. Stop after two ordinary corrections. The user handles upload. Sync only after explicit account connection.

## Mandatory production handoff

Before declaring Phase A complete or starting artwork run .venv/Scripts/python.exe scripts/production.py EPISODE --check-phase A. Require a zero exit. See PHASE_INPUTS and verify_handoff in scripts/story_assets.py. Record episode, selection, scope, owner, next_phase B, blockers, stop, inputs and review paths in handoff.json. Use time ranges in story.md, identical 30 fps clocks in board, acting and asset plan. List planned paths before art, verified paths thereafter. Mark missing cues with missing set true and [missing:ID] in MISSING_AUDIO.md. Recover absent inputs from approved evidence without rewriting the story, then rerun. Never invent a batch receipt or mark a screenplay alone complete.

Before a static Phase B handoff run the same check with B. Require the candidate hashes, audio sources, inspection report and previews. Keep candidates ineligible for reuse pending approval. A handoff check never waives the live collection, rights, supplied-source or rendering gates.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run story with relevant evidence IDs. Check 24 hours, 7 days, 30 days, history and evergreen contexts. Research each role via football-character-personality. Separate fan discussion from the incident. For new batches describe five different causal devices in mechanism and stop for selection.

## Permanent library
Require a current reuse plan before any design or production generation. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.
