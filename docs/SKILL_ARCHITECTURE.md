# Skill Architecture

[Character library and research](CHARACTER_LIBRARY.md) are shared services. Consult during casting and enforce the asset plan before generation. Keep selection and release owners unchanged.

The two [reference services](../research/reference-intelligence/REPORT.md) feed existing owners. Use before research decisions and during review. The selection boundary is unchanged.

## Phase 1 · 25 December 2026

[Creative Direction V3](../style-bibles/CREATIVE_DIRECTION_V3.md) supersedes older creative instructions. [football-meme-intelligence](../.agents/skills/football-meme-intelligence/SKILL.md) owns evidence before story development. [Gap report](CREATIVE_GAP_ANALYSIS.md) and [technical review](PHASE1_V3.md) record the change. No episode authorized. Preserve publication evidence, cut uncertainty, analytics and paused or archived work. Stop pending new scope.


[Creative Direction V2](../style-bibles/CREATIVE_DIRECTION_V2.md) preserves the routes below. Complete the timed visual board before acquiring assets. Use the shared written subtotal, independent feasibility and evidence-only Phase C scoring.

## Antigravity Conventions Used

Based on the installed Antigravity customization system (`agy-customizations` & `migrate-workflows`):

1. **Shared Project Rules (`AGENTS.md`)**
   - Placed at workspace root (`e:\FootballShortsStudio\AGENTS.md`), plain Markdown with **no frontmatter** (per Antigravity `rules.md`, standalone `AGENTS.md` files do not use frontmatter and are always loaded for the workspace).
   - Centralizes autonomous execution, zero paid expenditure, credit conservation, character consistency, original storytelling, factual accuracy, licensing, local rendering, file layout, security, and error handling—eliminating rule duplication inside individual skills.

2. **Workspace Skills (`.agents/skills/<skill-name>/SKILL.md`)**
   - All **30 specialized department skills** use standard YAML frontmatter (`name` lowercase-hyphenated + third-person `description`) and progressive disclosure.
   - Only `name` and `description` remain in default context; full instructions load strictly on demand when activated.

3. **Modern Workflows as Workflow Skills (`.agents/skills/wf-<workflow-name>/SKILL.md`)**
   - Per the installed Antigravity `migrate-workflows` specification, legacy `.agents/workflows/*.md` files are **deprecated**.
   - Implementing the **12 reusable workflows** as `.agents/skills/wf-*/SKILL.md` provides native **`/wf-*` slash command shortcuts** in the chat UI, semantic natural-language triggering, and direct relative links to the underlying department skills.

## Pipeline Integration Diagram

```mermaid
flowchart TD
    R["Dept 1: Research<br/>(news, trends, competitors, strategist)"] --> S["football-story-generator and explicit user selection"] --> C["Dept 2: Creative<br/>(reference analyst, writers, storyboard)"]
    C --> X["story-asset-collector · verified package"] --> A["Dept 3: Character & Animation<br/>(designer, consistency, prompts, rig, animator, camera)"]
    A --> P["Dept 4: Post-Production<br/>(audio, editor, local renderer)"]
    P --> G["Dept 5: Growth & Quality<br/>(retention, SEO, cover, fact-check, licence, QA, analytics)"]
    O["Dept 6: football-production-orchestrator"] -.-> R
    O -.-> C
    O -.-> A
    O -.-> P
    O -.-> G
    G -->|"Learnings & Backups"| O
```

## Credit & Execution Design

- **Single-agent default:** Every workflow runs sequentially in one context unless a specific tool (`image-generator` or `browser`) is strictly needed.
- **Asset-first gating:** `character-consistency-manager` and `storyboard-director` resolve reusable rigs, expressions, backgrounds, and SFX before any new asset generation happens.
- **Draft-before-final rendering:** `short-form-video-editor` + `video-rendering-engineer` iterate on fast `720x1280` previews before rendering final `1080x1920` exports.


## Selected creative path

Audit of skill and workflow descriptions, procedures, templates and production docs found competing pitch counts, a rigid pacing rule and no collector check for creative approval. Keep the existing specialists and [ownership map](SKILLS_CATALOG.md). These are ordered handoffs. Reference links and prerequisite checks do not invoke upstream tasks. Alternatives inside the writing step return to the same agent.

`competitor-shorts-analyst > football-trend-analyst > football-meme-intelligence > football-story-generator > selection > wf-story-generation > audience-retention-analyst > direction > finalize > wf-storyboard-generation > story-asset-collector`

Direction uses the selected tone writer. Finalization belongs to wf-story-generation. Collector readiness remains a separate downstream decision. Follow [the worksheet](../templates/stories/creative.md).

## Phase B execution

The collector and audio workflow consult [football-sound-finder](../.agents/skills/football-sound-finder/SKILL.md) for sound scouting. The audio designer owns the mix.

Directed route: story-asset-collector > wf-animation-production > football-animation-director > camera-and-motion-designer > wf-audio-and-editing > football-audio-designer > short-form-video-editor > wf-quality-review > wf-video-rendering

Character-consistency-manager maintains the channel universe throughout. This is a linear execution order, with QA before the final render. The [contract](PHASE_B.md) assigns each production decision once. No new skills.

## Phase C capability owners

Release route: wf-quality-review > video-quality-reviewer > wf-youtube-seo > youtube-shorts-seo-specialist > wf-post-production-learning > channel-performance-analyst

- shorts-creative-critic = video-quality-reviewer
- football-shorts-quality-controller = video-quality-reviewer
- youtube-shorts-growth-strategist = youtube-shorts-seo-specialist
- youtube-performance-tracker = channel-performance-analyst
- channel-performance-learning = channel-performance-analyst

[Operating guide](PHASE_C.md). The controller is reused at the draft and final decisions. Manual upload separates preparation from discovery. Learning is a saved input to the next batch, never a recursive invocation.
