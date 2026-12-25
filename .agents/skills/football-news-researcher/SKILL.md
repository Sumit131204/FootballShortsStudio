---
name: football-news-researcher
description: >-
  Researches current, verified football news including matches, transfers,
  rivalries, records, and emotional moments. Use when gathering factual
  football context for upcoming Shorts while separating verified facts from rumors.
---

# Football News Researcher

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- User or orchestrator requests current football news, match recaps, transfer updates, or recent controversies for Short ideation.
- Before writing any topical parody or story referencing recent real-world events.

## Required Inputs
- Target leagues, clubs, players, or timeframe (e.g., last 7 days, Champions League week).
- Optional topic focus (transfers, derby drama, managerial quotes, records).

## Expected Outputs
- A dated factual news brief saved in `research/football-news/` containing verified facts, rumors clearly separated, event dates, publication dates, and source URLs.

## Execution Procedure
1. Query authoritative football news sources via `search_web` for the requested timeframe and entities.
2. Cross-check key match scores, goal minutes, transfer statuses, or quotes across at least two independent sources where available.
3. Separate every item into **Verified Facts** (confirmed official/multi-source reporting) and **Unverified Rumors / Speculation**.
4. Record exact event date, article publication date, and full source URL for every entry.
5. Flag high-emotion or comedic visual moments (e.g., last-minute miss, touchline reaction, locker-room drama) suitable for 2D parody adaptation.

## Relevant Tools
- `search_web` — locate recent match reports, club announcements, and press quotes.
- `write_file` / `read_file` — save and reuse dated briefs in `research/football-news/`.

## Quality Checks
- Every factual claim has an event date, publication date, and source URL.
- Rumors are explicitly tagged `[RUMOR]` and never mixed with confirmed facts.
- Zero fabricated scores, dates, or quotes.

## Failure Handling
- If a date, quote, or transfer detail cannot be verified by two sources or official channels, mark it `UNVERIFIED — DO NOT PRESENT AS FACT` and exclude it from factual summaries.
- If `search_web` returns stale or conflicting results, narrow the query with club/competition and year/month.

## Skill Dependencies
- Feeds into: `football-trend-analyst`, `viral-opportunity-strategist`, `football-fact-checker`.

## Football Animation Example
- **Input:** "Champions League quarterfinal second legs this week."
- **Output:** Brief logging a 90+4' missed penalty, the exact match date and BBC/UEFA URLs, plus `[RUMOR]` transfer chatter—highlighting the comedic potential of a goalkeeper celebrating before the ball hits the post and bounces in.

## Output File Conventions
- Path: `research/football-news/YYYY-MM-DD_<topic-slug>.md`
- Sections: `Metadata`, `Verified Facts`, `Rumors & Speculation`, `Visual Parody Hooks`, `Sources`.

## Credit-Saving Instructions
- Run 2–4 targeted `search_web` queries instead of broad multi-page browsing.
- Check `research/football-news/` for an existing brief from the same week before searching again.
