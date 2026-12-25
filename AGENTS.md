# FootballShortsStudio — Shared Project Rules

**Standing workflow for every future Short.** Read the [creator's saved production preferences](docs/SHORTS_WORKFLOW.md) before starting or resuming. Present one checked result per stage. Record explicit user approval of that version before completion and advancement. Use the tracker in order from --submit to --approve to --complete. Handle routine tasks within the stage autonomously. Preserve the stop after five pitches and the scope of each permission.

For every new Short and resume use the [Shorts production tracker](.agents/skills/shorts-production-tracker/SKILL.md). Work one requested stage at a time. Story choice and written plan → visual assets → sound → characters and emotion charts → assembly and edit → draft review → final render and verification. Record evidence and stop at each stage unless the user explicitly groups stages. Always retain the five-story selection stop.

For every new or revised background and prop, follow the [studio reference method](style-bibles/CREATIVE_DIRECTION_V3.md#backgrounds-and-props). Review all 14 studies before choosing, reusing or creating artwork. Use the recordings as the sole aesthetic guide unless the user explicitly changes direction.

Before any character generation use [the permanent library](.agents/skills/football-character-library/SKILL.md) and [targeted research](.agents/skills/football-character-research/SKILL.md). Run a reuse plan and inspect candidates. Keep historical approvals scoped. Preserve the permanent ID across versions.

Before new creative work use [reference intelligence](.agents/skills/football-reference-intelligence/SKILL.md) and [personality](.agents/skills/football-character-personality/SKILL.md). Study evidence is excluded from asset sourcing.

For every new player design follow the [individuality check](style-bibles/CHARACTER_DESIGN_V3.md#individuality-check). Read the plan's player_design and inspect the matching recording moments before prompting. Share the ink and colour treatment across the cast. Never use another player's anatomy, expression or stance as the default.

Use the [cast notebook](research/reference-intelligence/characters/CAST.md) across sessions. For a new player apply the method in the plan to that player's own evidence. Save dated choices by identity and period following the [memory procedure](style-bibles/CHARACTER_DESIGN_V3.md#player-memory). Keep uncertain appearances under their recording role.

For every fresh story batch search current football news and interest signals first. Use the [14 story and scene studies](research/reference-intelligence/storytelling/STORIES.md) for craft and [check originality](templates/stories/editorial.md#freshness-and-originality) against all references, earlier batches and the current slate. Use scene captures for internal analysis only.

For sound searches and selected Shorts use [football-sound-finder](.agents/skills/football-sound-finder/SKILL.md) before audio collection and mixing. Consult the [14 listening studies](research/reference-intelligence/sound-design/MEMORY.md), decide which beat needs a sound or quiet, and verify use-specific rights. Study recordings never supply audio.

**Creative Direction V3** governs new work. Read [the operating standard](style-bibles/CREATIVE_DIRECTION_V3.md). Require the shot contract before episode artwork and a still brief for standalone tests. Score written evidence /50 and inspected work /100 with separate feasibility. Keep after-you-001 paused unless explicitly resumed. Christmas stays archived.

These rules apply across the entire `FootballShortsStudio` workspace. Specialized skills reference these shared rules instead of repeating them.

## 1. Execution & Credit Conservation

- **Autonomous Execution:** Complete assigned production stages autonomously without asking for routine confirmation on individual files, naming, or standard technical fixes. Continue through routine internal stages within the assigned scope. Check evidence at each transition and record incomplete work accurately. Stop at the requested boundary or a genuine blocker.
- **Single-Agent Default:** Execute tasks with a single agent by default. Do not spawn subagents, parallel workflows, or background daemons unless explicitly instructed or strictly required (e.g., `browser` / `image-generator`).
- **Credit Conservation:** Read targeted file ranges rather than entire large files. Reuse existing research, style bibles, templates, character rigs, and animation presets before generating anything new. Keep prompts, tool outputs, and reports concise. Follow [ai-credit-optimizer](.agents/skills/ai-credit-optimizer/SKILL.md) and [CREDIT_OPTIMIZATION_GUIDE.md](docs/CREDIT_OPTIMIZATION_GUIDE.md): load only relevant skills (never the full catalogue at once), prefer local scripts/FFmpeg over AI reasoning, cache research, render `720x1280` drafts incrementally before `1080x1920` finals, and state a concise pre-task recommendation (thinking level `LOW`/`MEDIUM`/`HIGH`, relevant skills, parallel agents `No`, reusable assets/research) before major tasks. Never invent credit figures or claim to change thinking levels programmatically.
- **Error Handling:** Automatically diagnose and resolve ordinary tool, path, script, or FFmpeg errors (e.g., filter syntax, missing output directories, malformed JSON). If a non-critical tool is unavailable, use a documented free fallback and record the limitation.

## 2. Budget & Tooling Boundaries

- **Zero Mandatory Paid Expenditure:** Use only free, open-source, or local tools (`FFmpeg`, `FFprobe`, `yt-dlp`, Python `.venv` with `Pillow`/`OpenCV`/`NumPy`, `Node.js`, and approved local/browser tools).
- **No Paid Activation:** Never enable paid APIs, paid SaaS renderers, cloud GPU services, or commercial subscriptions without explicit user approval.
- **Local Rendering Priority:** All preview and final video rendering must run locally on Windows (NVIDIA RTX 3050, 4 GB VRAM, 16 GB RAM). Target `1080x1920`, `30 FPS`, `H.264` (`libx264`), `AAC`, `-pix_fmt yuv420p`, `+faststart` for final Shorts (`20–45s`), and `720x1280` or lower for fast drafts.
- **No Unnecessary Dependencies:** Do not install heavy ML models, Blender, ComfyUI, Ollama, or web app frameworks unless explicitly approved for a specific stage.

## 3. Creative Integrity, Accuracy & Licensing

- **Original Storytelling:** Create original 2D football parody, comedy, emotional, and dramatic Shorts inspired by proven pacing principles. Never copy another creator's script, visuals, or exact video. Clearly distinguish fictional parody from real football events.
- **Factual Accuracy:** Never fabricate football news, match results, transfer details, quotes, or competitor analytics. Always record event dates, publication dates, and source URLs for factual claims, and explicitly mark unverified rumors or unavailable metrics.
- **Asset Licensing:** Track source, author, and license for every music track, SFX, font, image, and tool in an asset license manifest. Never reuse competitor video/audio clips or assets with unverified or non-commercial licenses in monetizable exports. Flag impersonation or misleading endorsement risks.

## 4. Production Assets, Consistency & Organization

- **Unavailable characters** Apply [story exclusions](templates/stories/editorial.md#character-availability) before any pitch, script, selection or cast change. Persist confirmed generation failures without a usable character in [project memory](stories/unavailable_characters.json). Exclude stories about or involving those people, even indirectly.

- **Story choice** Use [football-story-generator](.agents/skills/football-story-generator/SKILL.md) for new story batches and numbered choices. Stop after five ranked stories until the user chooses one. No production assets, character generation or animation before selection. A chosen story authorizes its production package. Keep independent episodes separate.
- **Creative review** Use the [creative workflow](templates/stories/creative.md) after explicit selection and before boarding or asset work. Review only that concept. Reuse cached incident opportunities and [patterns](style-bibles/CREATIVE_PATTERNS.md). Stop on unresolved creative blockers after at most two ordinary revisions.
- **Selected episode assets** After the chosen screenplay and storyboard, run [story-asset-collector](.agents/skills/story-asset-collector/SKILL.md). Require a fresh passing live manifest before HyperFrames episode animation. Isolated review shots may precede readiness. Follow [shared resume instructions](docs/AGENT_HANDOFF.md).
- **V3 research and acting** Run [football-meme-intelligence](.agents/skills/football-meme-intelligence/SKILL.md) for all relevant roles before pitches and screenplays. Research missing evidence automatically. Use [character generator](.agents/skills/football-character-generator/SKILL.md) for designs, actions and expressions. Inspect [primary evidence](style-bibles/REFERENCE_ANALYSIS_V3.md) for technique and use dated licensed identity research. Require supplied source for public-figure animation. Check roster, period, scene needs and continuity. No mandatory legacy master. Register approved assets. Use complete replacements or whole heads on cleared bodies. Apply [acting](style-bibles/CHARACTER_ACTING_V3.md) and validate the hardest reaction before full production.

- **Character Consistency:** Maintain strict character identity sheets (proportions, kit colors, hair, facial features, accessories, line style) in `assets/characters/`. Never alter or regenerate an approved reference-first character design when an existing asset or expression variant can be reused.
- **Reusable Assets First:** Store reusable character rigs/sheets in `assets/characters/`, expressions in `assets/expressions/`, backgrounds in `assets/backgrounds/`, props in `assets/props/`, audio in `assets/music/` and `assets/sound-effects/`, and motion patterns in `animation-presets/`.
- **Workspace Organization:**
  - `research/football-news/` & `research/competitors/` — dated markdown/JSON research reports
  - `style-bibles/` — visual style rules and reference analysis reports
  - `templates/` — story, storyboard, and license manifest templates
  - `episodes/<episode-slug>/` — per-episode `story.md`, `storyboard.json`, `audio/`, `renders/`, `qa_report.md`, `seo.md`
  - `exports/` — verified final `1080x1920` `.mp4` Shorts and cover frames
  - `backups/` — milestone backups before destructive edits or skill updates
  - `scripts/` — reusable local Python/Node/PowerShell utilities

## 5. Security & Stage Gates

- **Credential & Security Hygiene:** Never hardcode, log, or expose API keys, tokens, cookies, or local credentials. Never bypass sandboxes, paywalls, or anti-bot checks.
- **Approvals:** Routine internal stage transitions require no repeat confirmation. Respect explicit scope limits. Obtain approval for destructive operations, payments, external publication and scope expansion. Follow mandatory security and sandbox approvals. These instructions supersede older routine approval checkpoints in studio skills and guides.

## Phase C

For preview problems, release QA, publishing preparation, channel connection, upload registration, analytics, experiments, learning or recovery follow [Phase C](docs/PHASE_C.md). Use the controller before final rendering and again on the final package. Never upload. Performance inputs never override explicit selection.

## Phase E 1.0

Use [acting and review](style-bibles/PHASE_E.md) for the shot contract, acting_beats, physical contact review and versioned learning after every pilot or completed Short.
