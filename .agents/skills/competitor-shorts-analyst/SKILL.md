---
name: competitor-shorts-analyst
description: >-
  Researches public football animation Shorts to extract observable metadata,
  view velocity where computable, and structural storytelling principles without
  fabricating private analytics or copying creator videos.
---

# Competitor Shorts Analyst

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- User requests competitor benchmarking or inspiration research in the football animation niche.
- Before designing channel positioning or validating hook patterns.

## Required Inputs
- Channel names, Short URLs, or search keywords for football animation Shorts.
- Optional locally downloaded authorized clips (if provided by user).

## Expected Outputs
- A competitor analysis report in `research/competitors/` containing only directly observed public metrics, calculated views/day (only when dates and views exist), and reusable creative principles.

## Execution Procedure
1. Gather publicly visible metadata (title, channel, views, likes, comment count, publication date, duration) via `search_web` or authorized inspection.
2. Compute `views_per_day = total_views / days_since_publish` **only** when both exact view count and publication date are observed; otherwise write `Insufficient data`.
3. Analyze hooks, pacing, and endings **only** for videos whose content was directly observed (e.g., local authorized video/frames or verified transcript). Never claim to have watched an inaccessible video.
4. Distill abstract, reusable principles (e.g., "0–2s exaggerated reaction face before title text") without copying character designs, audio, or scripts.
5. Save report to `research/competitors/`.

## Relevant Tools
- `search_web` — locate public football animation Short URLs and visible metadata.
- `run_command` (`yt-dlp --dump-json` if approved, or `ffprobe` on local files) — inspect public/local duration and metadata.
- `write_file` — save competitor reports.

## Quality Checks
- Private retention graphs, CTR, and unprinted metrics are never fabricated.
- Every visual claim cites either an inspected local frame/clip or is marked `Visuals not inspected`.
- Zero 1:1 cloning of competitor scripts or characters.

## Failure Handling
- If YouTube blocks metadata scraping or hides upload date/likes, record `Metric Unavailable` and analyze only verified fields.

## Skill Dependencies
- Feeds into: `viral-opportunity-strategist`, `audience-retention-analyst`, `youtube-shorts-seo-specialist`.
- Related: `reference-video-analyst`.

## Football Animation Example
- **Input:** Two public 2D football comedy Shorts (~28s and ~35s).
- **Output:** Table logging visible durations and view counts, noting `views/day` where dates exist, and extracting the principle: *open mid-disaster (referee holding red card) before rewinding 10 seconds to show the silly foul*.

## Output File Conventions
- Path: `research/competitors/YYYY-MM-DD_<niche-or-channel>.md`

## Credit-Saving Instructions
- Analyze 3–5 representative Shorts per report rather than dozens.
- Use `--skip-download --dump-json` when only metadata is needed instead of downloading full video files.

## Football Shorts intelligence

Read [cached comparisons](../../../research/competitors/2026-12-24-creative.md) and reuse by video ID. Refresh volatile fields only. Sample animation, interview parody, rivalries, emotional returns, locker rooms, memes, fans, incident coverage and player reactions. Log missed categories. Seek ordinary uploads alongside hits using several adjacent same-channel Shorts of similar age and format. Record channel size and snapshot dates where visible. Compare with the matched median if defensible. Mark small or search-biased samples explicitly.

Each dated record needs URL, upload and observation dates, format, topic, featured people, freshness, public counts and duration where available. Separate observed opening, arc, visual device, interaction and payoff from metadata hypotheses. Label comment themes by sample and source. No visual conclusions from transcript alone. Record gaps, skip zero-day rates and flag stale counts. Discuss recognition, channel reach and format confounds. No causal claims. Pass an abstract test idea from the [pattern library](../../../style-bibles/CREATIVE_PATTERNS.md) to the trend analyst.
