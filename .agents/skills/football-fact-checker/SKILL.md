---
name: football-fact-checker
description: >-
  Verifies all real-world football claims—names, match dates, scores,
  transfers, trophies, and stats—against authoritative sources and enforces
  clear separation between factual reporting and fictional parody.
---

# Football Fact Checker

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- Any script, SEO metadata, news brief, or video caption mentions real players, clubs, scores, transfers, records, or dates.

## Required Inputs
- Draft text (`story.md`, `seo.md`, or `research/football-news/*.md`) containing football claims.

## Expected Outputs
- Fact-check report (`PASS` / `CORRECTIONS REQUIRED`) listing every claim, verification status, corrected values, and source URLs.

## Execution Procedure
1. Extract every factual assertion (player spelling, club affiliation, match score, date, competition stage, trophy count, quote).
2. Verify each assertion via `search_web` against official club/league/reputable sports sources (FIFA, UEFA, Premier League, BBC Sport, ESPN, Transfermarkt/official announcements).
3. Flag outdated squad rosters, misquoted statistics, or ambiguous parody lines that could be mistaken for real-world defamation or false news.
4. Require `[FICTIONAL PARODY]` framing on any comedic exaggeration involving real football personas.

## Relevant Tools
- `read_file` — read draft scripts, SEO files, or news briefs.
- `search_web` — verify stats, dates, and official records.
- `write_file` — log verification table if stored in episode folder.

## Quality Checks
- 100% of stated real-world facts match current verified sources with cited URLs.
- Parody exaggerations are clearly labeled fictional and non-defamatory.

## Failure Handling
- If a specific stat or quote cannot be confirmed from a reliable primary/reputable source, instruct the writer to remove or replace it with a clearly fictional scenario.

## Skill Dependencies
- Depends on: `football-news-researcher` / story writers / `youtube-shorts-seo-specialist`.
- Feeds into: `video-quality-reviewer`, `football-production-orchestrator`.

## Football Animation Example
- **Check:** Script joke mentions *"winning the treble in 2022"*. Fact-checker verifies Manchester City's treble was `2022–23` (June 2023 final), correcting the caption from `2022` to `2023`.

## Output File Conventions
- `episodes/<episode-slug>/fact_check.md` (or inline verification section in `qa_report.md`)

## Credit-Saving Instructions
- Batch all claims from a single script into 1–2 concise `search_web` queries rather than searching each word separately.
