# Skills Catalog

[Football sound finder](../.agents/skills/football-sound-finder/SKILL.md) · Automatic or `$football-sound-finder` · Search SFX and ambience, choose music direction and silence, return episode-scoped candidates and missing cues. See [finder commands](SOUND_FINDER.md).

[Character library](../.agents/skills/football-character-library/SKILL.md) owns registration, versions and reuse. [Character research](../.agents/skills/football-character-research/SKILL.md) owns targeted public research and cache refresh.

[Reference intelligence](../.agents/skills/football-reference-intelligence/SKILL.md) owns evidence indexing. [Personality](../.agents/skills/football-character-personality/SKILL.md) owns individual behavior retrieval.

## Phase 1 · 25 December 2026

[Creative Direction V3](../style-bibles/CREATIVE_DIRECTION_V3.md) supersedes older creative instructions. [football-meme-intelligence](../.agents/skills/football-meme-intelligence/SKILL.md) owns evidence before story development. [Gap report](CREATIVE_GAP_ANALYSIS.md) and [technical review](PHASE1_V3.md) record the change. No episode authorized. Preserve publication evidence, cut uncertainty, analytics and paused or archived work. Stop pending new scope.


[V2 responsibilities and 14 revised skills](../style-bibles/CREATIVE_DIRECTION_V2.md#implementation-record). Backgrounds remain with the prompt engineer and collector. No new skill or route.

Complete catalog of all **30 specialized studio skills** and **12 workflow skills** in `.agents/skills/` (42 total).

## Department 1 — Research

| Skill | Purpose | Activation Method | Dependencies | Expected Outputs |
| --- | --- | --- | --- | --- |
| `football-news-researcher` | Gather verified football matches, transfers, quotes, and emotional moments | Automatic / `/football-news-researcher` | None | `research/football-news/YYYY-MM-DD_<topic-slug>.md` |
| `football-trend-analyst` | Identify trending clubs/players/memes with visual story fit | Automatic / `/football-trend-analyst` | `football-news-researcher` | `research/football-news/YYYY-MM-DD_trends_<slug>.md` |
| `competitor-shorts-analyst` | Analyze public competitor metadata & abstract storytelling principles | Automatic / `/competitor-shorts-analyst` | None | `research/competitors/YYYY-MM-DD_<niche>.md` |
| `viral-opportunity-strategist` | Generate & heuristically score 3–5 original Short pitches | Automatic / `/viral-opportunity-strategist` | `football-news-researcher`, `football-trend-analyst`, `competitor-shorts-analyst`, `character-consistency-manager` | `research/football-news/YYYY-MM-DD_concept-slate.md` |

## Department 2 — Creative

| Skill | Purpose | Activation Method | Dependencies | Expected Outputs |
| --- | --- | --- | --- | --- |
| [football-story-generator](../.agents/skills/football-story-generator/SKILL.md) | Five verified options and user selection | Automatic / `/football-story-generator` | Research, writers, optimizer | `stories/batches/` |
| `football-comedy-writer` | Script visual-first 20–45s football parody stories | Automatic / `/football-comedy-writer` | `viral-opportunity-strategist`, `football-fact-checker` | `episodes/<slug>/story.md` |
| `emotional-football-story-writer` | Script heartfelt loyalty/redemption/underdog visual Shorts | Automatic / `/emotional-football-story-writer` | `viral-opportunity-strategist`, `football-fact-checker` | `episodes/<slug>/story.md` |
| `dramatic-football-story-writer` | Script fast-paced rivalry/suspense/twist Shorts | Automatic / `/dramatic-football-story-writer` | `viral-opportunity-strategist`, `football-fact-checker` | `episodes/<slug>/story.md` |
| `reference-video-analyst` | Extract frames/audio metrics from authorized references via FFmpeg | Explicit authorization / `/reference-video-analyst` | None | `references/images/<ref>/`, `style-bibles/<ref>_analysis.md` |
| `storyboard-director` | Convert `story.md` into timestamped 9:16 shots + Pillow sheet | Automatic / `/storyboard-director` | Writers, `character-consistency-manager` | `episodes/<slug>/storyboard.json`, `storyboard.md`, `storyboard_sheet.png` |

## Department 3 — Character and Animation

| Skill | Purpose | Activation Method | Dependencies | Expected Outputs |
| --- | --- | --- | --- | --- |
| [story-asset-collector](../.agents/skills/story-asset-collector/SKILL.md) | Selected scene inventory, acquisition, queue and readiness | After storyboard or resume | Character, audio, rights and QA | [Package contract](../templates/stories/collection.md) |
| `football-character-generator` | Research identities, reuse masters, plan story states and align sprites | Automatic / `/football-character-generator` | Character, storyboard, animation, QA and optimizer skills | `identity.json`, `asset_plan.json`, sequences and previews |
| `football-character-designer` | Design original 2D caricature turnaround & expression sheets | After style bible / `/football-character-designer` | `reference-video-analyst`, `image-prompt-engineer` | `assets/characters/<id>/`, `assets/expressions/<id>/` |
| `character-consistency-manager` | Track `identity.json`, enforce asset reuse, catch off-model drift | Automatic / `/character-consistency-manager` | `football-character-designer` | `identity.json`, `CHARACTER_REGISTRY.md`, `PASS/FAIL` audit |
| `image-prompt-engineer` | Craft modular consistent prompts for 2D characters/props/BGs | Automatic / `/image-prompt-engineer` | `reference-video-analyst`, `character-consistency-manager` | `prompts.md` specs |
| `character-rigging-engineer` | Separate transparent PNG/SVG parts, define `rig.json` pivots | Automatic / `/character-rigging-engineer` | `football-character-designer`, `character-consistency-manager` | `assets/characters/<id>/rig/rig.json`, `parts/*.png` or `rig.svg` |
| `football-animation-director` | Animate expressive acting (squash/stretch, anticipation, cycles) | Automatic / `/football-animation-director` | `storyboard-director`, `character-rigging-engineer`, `reference-video-analyst` | `episodes/<slug>/scenes/`, `animation-presets/*.json` |
| `camera-and-motion-designer` | Design 9:16 pans, punch zooms, tracking, and impact shakes | Automatic / `/camera-and-motion-designer` | `storyboard-director`, `football-animation-director` | `camera_tracks.json`, `animation-presets/camera_*.json` |

## Department 4 — Post-Production

| Skill | Purpose | Activation Method | Dependencies | Expected Outputs |
| --- | --- | --- | --- | --- |
| `football-audio-designer` | Mix synced SFX, crowd bed, music, silence, and cleared TTS | Automatic / `/football-audio-designer` | `storyboard-director`, `copyright-and-licence-reviewer` | `episodes/<slug>/audio/audio_plan.json`, `master_mix.wav` |
| `short-form-video-editor` | Assemble scenes, tighten pacing, add safe-zone captions, draft MP4 | Automatic / `/short-form-video-editor` | `football-animation-director`, `camera-and-motion-designer`, `football-audio-designer` | `edit_timeline.json`, `renders/draft_720x1280.mp4` |
| `video-rendering-engineer` | Local `1080x1920` 30fps H.264/AAC render & `ffprobe` verification | Automatic / `/video-rendering-engineer` | `short-form-video-editor`, `football-audio-designer` | `exports/<slug>.mp4`, `ffprobe` summary |

## Department 5 — Growth and Quality

| Skill | Purpose | Activation Method | Dependencies | Expected Outputs |
| --- | --- | --- | --- | --- |
| `audience-retention-analyst` | Audit 0–3s hook, visual pacing, punchline & rewatchability | Automatic / `/audience-retention-analyst` | `storyboard-director` or `short-form-video-editor` | `episodes/<slug>/retention_audit.md` |
| `youtube-shorts-seo-specialist` | Craft mobile-safe titles, description, tags, hashtags, pinned comment | Automatic / `/youtube-shorts-seo-specialist` | `football-trend-analyst`, `competitor-shorts-analyst`, `football-fact-checker` | `episodes/<slug>/seo.md` |
| `cover-frame-designer` | Extract & pick crisp high-contrast Shorts cover frames | Automatic / `/cover-frame-designer` | `video-rendering-engineer` | `episodes/<slug>/covers/cover_opt*.png`, `cover_notes.md` |
| `football-fact-checker` | Verify real football stats/dates/names & parody separation | Automatic / `/football-fact-checker` | Research/Creative/SEO inputs | `fact_check.md` / `qa_report.md` section |
| `copyright-and-licence-reviewer` | Audit commercial rights for music, SFX, fonts, visuals & tools | Automatic / `/copyright-and-licence-reviewer` | Asset lists | `docs/ASSET_LICENSES.md`, `CLEARED/BLOCKED` verdict |
| `video-quality-reviewer` | Inspect technical specs, A/V sync, continuity & visual glitches | Automatic / `/video-quality-reviewer` | `video-rendering-engineer`, `character-consistency-manager`, `football-fact-checker`, `copyright-and-licence-reviewer` | `episodes/<slug>/qa_report.md` |
| `channel-performance-analyst` | Analyze real user-supplied YouTube Analytics across episodes | On user analytics / `/channel-performance-analyst` | User analytics + `audience-retention-analyst` | `research/competitors/channel_performance_YYYY-MM.md` |

## Department 6 — Management

| Skill | Purpose | Activation Method | Dependencies | Expected Outputs |
| --- | --- | --- | --- | --- |
| `football-production-orchestrator` | Coordinate minimal required skills, state, backups & stage gates | Automatic / `/football-production-orchestrator` | Coordinates Depts 1–5 + `ai-credit-optimizer` | `docs/PRODUCTION_STATE.md`, `backups/` |
| `ai-credit-optimizer` | Recommend thinking level, selective skill loading, caching, reuse & local processing | Automatic before major tasks / `/ai-credit-optimizer` | Integrates with orchestrator & all `wf-*` workflows | 4-line Pre-Task Optimization Brief, lean `PRODUCTION_STATE.md` |


## Phase A capability ownership

| Capability | Existing owner |
|---|---|
| football-shorts-intelligence | [competitor-shorts-analyst](../.agents/skills/competitor-shorts-analyst/SKILL.md) |
| shorts-retention-engineer | [audience-retention-analyst](../.agents/skills/audience-retention-analyst/SKILL.md) |
| football-comedy-director | [football-comedy-writer](../.agents/skills/football-comedy-writer/SKILL.md) |
| creative-screenplay-optimizer | [wf-story-generation](../.agents/skills/wf-story-generation/SKILL.md) |

The emotional writer owns emotional direction. The trend analyst interprets incident evidence. Only the generator ranks five options. The strategist advises on alternatives. Use [review instructions](../templates/stories/creative.md).
