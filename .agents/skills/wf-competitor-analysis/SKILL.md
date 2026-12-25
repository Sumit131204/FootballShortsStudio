---
name: wf-competitor-analysis
description: >-
  Workflow for benchmarking public football animation Shorts, computing views/day
  where valid, and extracting original storytelling principles. Trigger via
  /wf-competitor-analysis or natural language.
---

# Workflow: Competitor Analysis

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

## Steps
1. **Collect Public Competitor Data:** Follow [competitor-shorts-analyst](../competitor-shorts-analyst/SKILL.md) to gather public titles, views, likes, durations, and dates without fabricating unavailable metrics.
2. **Distill Creative Principles:** Extract abstract hook, pacing, and ending principles (no 1:1 copying).
3. **Synthesize Opportunities:** Optionally feed findings into [viral-opportunity-strategist](../viral-opportunity-strategist/SKILL.md) to refresh concept pitches.
4. **Save & Update State:** Save dated report in `research/competitors/` and update `docs/PRODUCTION_STATE.md`.
