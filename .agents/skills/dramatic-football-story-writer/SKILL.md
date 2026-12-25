---
name: dramatic-football-story-writer
description: >-
  Writes suspenseful, fast-paced 20-45s football Shorts built around rivalries,
  tension, twists, and high-stakes payoffs without misleading factual claims.
  Use for intense derby or tournament drama Shorts.
---

# Dramatic Football Story Writer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Consult [STORYTELLING_PLAYBOOK.md](../../../style-bibles/STORYTELLING_PLAYBOOK.md) and [EMOTIONAL_STORYTELLING_PLAYBOOK.md](../../../style-bibles/EMOTIONAL_STORYTELLING_PLAYBOOK.md).

## Activation Conditions
- Concept centers on penalty-shootout tension, derby rivalry, red-card twists, tactical mind games, or cliffhanger reversals.

## Required Inputs
- Rivalry/conflict premise, runtime target (20–40s), and cast characters.

## Expected Outputs
- A fast-paced suspense script in `episodes/<episode-slug>/story.md` with escalating shot tempo, misdirection, and twist resolution.

## Execution Procedure
1. Open mid-tension in seconds 0–3 (sweat drop, tight eye close-up, referee reaching for pocket, ticking match clock).
2. Escalate stakes using tightening shot rhythm (wide → medium → extreme close-up eyes/boots) and false expectations.
3. Deliver a clean, surprising twist or decisive climax in the final 5 seconds.
4. Ensure any reference to real footballers is clearly framed as fictional drama/parody and avoids false factual allegations.
5. Save to `episodes/<episode-slug>/story.md`.

## Relevant Tools
- `read_file` — check character sheets and templates.
- `write_file` — write `story.md`.

## Quality Checks
- Tension escalates every 4–6 seconds with clear visual beats.
- Twist makes immediate sense on rewatch (rewatch loop value).
- Zero misleading factual claims about real individuals.

## Failure Handling
- If the twist feels confusing in text, add a 1-second visual clue earlier in the script (Chekhov's prop, e.g., wind blowing the corner flag).

## Skill Dependencies
- Depends on: `viral-opportunity-strategist`, `football-fact-checker`.
- Feeds into: `storyboard-director`, `camera-and-motion-designer`, `audience-retention-analyst`.

## Football Animation Example
- **Premise:** 90+5' penalty shootout—goalkeeper and striker lock eyes in intense slow-motion anime-style tension; keeper points left, striker smirks and shoots right—only for the wind/mud to stop the ball on the goal line while both freeze in shock.

## Output File Conventions
- Path: `episodes/<episode-slug>/story.md`

## Credit-Saving Instructions
- Hold framing until the viewer needs new information.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run story with relevant evidence IDs. Check 24 hours, 7 days, 30 days, history and evergreen contexts. Research each role via football-character-personality. Separate fan discussion from the incident. For new batches describe five different causal devices in mechanism and stop for selection.
