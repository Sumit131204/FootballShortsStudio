---
name: viral-opportunity-strategist
description: >-
  Synthesizes football news, trend signals, and competitor principles into
  original 20-45s Short concepts ranked by a transparent heuristic scorecard.
  Use when choosing which Short concept to greenlight next.
---

# Viral Opportunity Strategist

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- Selecting the next episode concept from recent news, trends, and competitor findings.
- Brainstorming a batch of five ranked Short pitches before scripting.

## Required Inputs
- Latest files from `research/football-news/` and `research/competitors/` (if available).
- Existing character inventory in `assets/characters/` (for separate feasibility only).

## Expected Outputs
- A ranked pitch slate scoring five original concepts using transparent heuristics (never presented as real probability or guaranteed virality).

## Execution Procedure
1. Read recent briefs in `research/football-news/` and `research/competitors/`, plus list existing assets in `assets/characters/`.
2. Compare fictional rules, interacting characters and reversal mechanisms for five distinct verified events. Supply alternate angles to football-story-generator.
3. Apply the [V3 evidence rubric](../../../style-bibles/CREATIVE_DIRECTION_V3.md). Rate written concept /20, hook /15 and emotional or comedic logic /15. Keep separate feasibility /5 and cite constraints. Do not predict performance.
4. Stop at five ranked choices. Only the user selects.

## Relevant Tools
- `read_file` — inspect research briefs and asset inventories.
- `write_file` — save concept slate to `research/football-news/` or `episodes/<slug>/`.

## Quality Checks
- Every concept fits 20–45s vertical format and avoids copyrighted footage.
- Scoring rationale is transparent and explicitly avoids guaranteeing virality.
- Asset reuse is factored into Production Feasibility.

## Failure Handling
- If verified evidence is insufficient, record the shortfall and research gaps.

## Skill Dependencies
- Depends on: `football-news-researcher`, `football-trend-analyst`, `competitor-shorts-analyst`, `character-consistency-manager`.
- Feeds into: `football-comedy-writer`, `emotional-football-story-writer`, `dramatic-football-story-writer`.

## Football Animation Example
- **Input:** News of a heated penalty taker argument + existing "Striker A" and "Captain B" character rigs.
- **Output** Compare two possible consequences of the argument in an invented football institution. Describe how each would play silently.

## Output File Conventions
- Path: `research/football-news/YYYY-MM-DD_concept-slate.md`

## Credit-Saving Instructions
- Produce concise 5-line pitches per concept; expand only the chosen winner into a full script.

## Batch boundary

For football-story-generator requests supply comparative advice only. Skip the standalone slate and duplicate scoring. Use the event opportunities and the generator's five-option rubric. Never select or finalize an episode.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run story with relevant evidence IDs. Check 24 hours, 7 days, 30 days, history and evergreen contexts. Research each role via football-character-personality. Separate fan discussion from the incident. For new batches describe five different causal devices in mechanism and stop for selection.
