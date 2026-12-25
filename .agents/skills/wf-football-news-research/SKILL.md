---
name: wf-football-news-research
description: >-
  Workflow for researching verified current football news, analyzing trends,
  fact-checking claims, and pitching ranked 20-45s Short concepts. Trigger via
  /wf-football-news-research or natural language.
---

# Workflow: Football News Research

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

For new story options or numbered selections, defer to [football-story-generator](../football-story-generator/SKILL.md). Never auto-select or start production on an unselected batch.

## Steps
1. **Gather Verified News:** Follow [football-news-researcher](../football-news-researcher/SKILL.md) to collect dated facts and clearly separated `[RUMOR]` items into `research/football-news/`.
2. **Analyze Trends:** Follow [football-trend-analyst](../football-trend-analyst/SKILL.md) to score topical relevance and visual comedy/drama potential (marking missing trend metrics explicitly).
3. **Fact-Check Claims:** Follow [football-fact-checker](../football-fact-checker/SKILL.md) on all selected factual dates, scores, and player/club names.
4. **Generate Ranked Pitches:** Follow [viral-opportunity-strategist](../viral-opportunity-strategist/SKILL.md) to produce 3–5 ranked concepts (checking `assets/characters/` for asset reuse).
5. **Update State:** Update `docs/PRODUCTION_STATE.md` and present the top pitch for approval.
