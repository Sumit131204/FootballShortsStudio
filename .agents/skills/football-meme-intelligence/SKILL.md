---
name: football-meme-intelligence
description: Research football personalities, clubs, rivalries, fan jokes, celebrations and reactions before pitches, scripts, design and acting. Refresh missing or stale evidence automatically.
---

# Football meme intelligence

## Activation Conditions
Before any pitch or screenplay and on every cast, incident or era change. Use [studio rules](../../../AGENTS.md).

## Required Inputs
Period, all named roles, supporter and club context, rivalry, event date and intended audience.

## Expected Outputs
Validated dated records plus a use or decline decision with one visible reason per relevant subject.

## Execution Procedure
1. Follow the [guide](../../../style-bibles/FOOTBALL_MEME_GUIDE.md). Run scripts/football_memes.py with quoted subjects, including secondary cast. Inspect hits for period fit.
2. On exit 2 immediately run public web research for returned queries, adding club, date, local spelling and primary sources. Verify origins against dated reporting and distinguish fan interpretation. Research missing angles even on a cache hit. Do not ask for a player list.
3. Add reviewed evidence via the add command. Rerun lookup. Supply meme_subjects, meme_ids, meme_decision, visible_cause, hold_reason and silent_payoff before batch review. Recheck selected cast before writing. Never force a joke.

## Relevant Tools
Web search, club archives, local Python and [cache](../../../research/football-memes/evidence.json).

## Quality Checks
Verify identity, date, provenance, current status and whether a neutral viewer can read the cause. Reject fabricated claims and endorsement.

## Failure Handling
Record substantiated no-match after checking sources. If access fails retain the research blocker. No invented attribution.

## Skill Dependencies
[Story intake](../football-story-generator/SKILL.md), [design](../football-character-designer/SKILL.md), [performance](../football-animation-director/SKILL.md).

## Football Animation Example
The United Strand is evidence of prolonged waiting. Do not infer a current streak from an old report.

## Output File Conventions
research/football-memes/*.json as arrays with unique dated IDs. Keep evidence separate from artwork.

## Credit-Saving Instructions
Query cache first, refresh only missing, disputed or time-sensitive claims.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run story with relevant evidence IDs. Check 24 hours, 7 days, 30 days, history and evergreen contexts. Research each role via football-character-personality. Separate fan discussion from the incident. For new batches describe five different causal devices in mechanism and stop for selection.
