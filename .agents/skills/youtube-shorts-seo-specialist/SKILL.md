---
name: youtube-shorts-seo-specialist
description: >-
  Researches relevant football search keywords and public competitor metadata
  to craft accurate, high-clarity YouTube Shorts titles, descriptions, hashtags,
  tags, and pinned comments without keyword stuffing or misleading claims.
---

# YouTube Shorts SEO Specialist

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- Episode is finalized or nearing export and needs YouTube Shorts upload metadata.

## Required Inputs
- `episodes/<episode-slug>/story.md` and final duration
- Optional competitor keyword notes from `research/competitors/`

## Expected Outputs
- Upload metadata pack saved to `episodes/<episode-slug>/seo.md` (5 title options, concise description with parody disclosure if applicable, 3–5 focused hashtags, clean tags, and a pinned comment prompt).

## Execution Procedure
1. Extract core entities/themes from `story.md` (football scenario, comedy/emotion angle, parody status).
2. Run 1–2 `search_web` checks if needed to verify exact spelling of competitions, clubs, or trending phrasing.
3. Draft 5 concise curiosity-driven titles (`<= 55` characters so mobile Shorts UI doesn't truncate the hook) without clickbait lies.
4. Write a 2–3 sentence description including natural keywords and an explicit parody note when fictionalizing real-world football moments.
5. Add 3–5 relevant hashtags (e.g., `#football`, `#footballshorts`, `#2danimation`, `#soccercomedy`) + focused tags, avoiding irrelevant spam tags.
6. Write 1 engaging pinned comment question encouraging debate/replays.

## Relevant Tools
- `read_file` — inspect `story.md` and `research/competitors/`.
- `search_web` — verify keyword phrasing/spelling when topical.
- `write_file` — save `seo.md`.

## Quality Checks
- Titles are truthful to the Short's actual content and fit under ~55 characters.
- No misleading impersonation ("OFFICIAL MATCH HIGHLIGHTS") or tag stuffing.
- Fictional parody shorts clearly avoid claiming real news/events happened.

## Failure Handling
- If a trending hashtag carries ambiguous/off-topic associations, replace it with clear football animation tags.

## Skill Dependencies
- Depends on: `football-trend-analyst`, `competitor-shorts-analyst`, `football-fact-checker`.
- Feeds into: `football-production-orchestrator`.

## Football Animation Example
- **Episode:** Goalkeeper accidentally scores from his own box after slipping on a banana peel joke.
- **Title Option 1:** `When the Goalkeeper Scores by Accident 😭⚽` (41 chars)
- **Pinned Comment:** `Have you ever scored a fluke goal like this in Sunday League? 👇`

## Output File Conventions
- `episodes/<episode-slug>/seo.md`

## Credit-Saving Instructions
- Maintain a base hashtag/tag template in `templates/` so SEO packs need minimal fresh searching.

## Phase C

Generate the final publishing package through [Phase C](../../../docs/PHASE_C.md). Use the inspected cut and eligible channel findings for five distinct titles, recommendation, description, tags, cover timestamp, audience, topic, pinned question and documented source, attribution and disclosure decisions. Leave timing null without evidence. Recheck policy and claims before the controller runs. Never upload.
