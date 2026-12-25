---
name: emotional-football-story-writer
description: >-
  Writes heartfelt, character-driven 20-45s animated football stories centered
  on friendship, sacrifice, defeat, redemption, and respect through visual
  storytelling. Use when crafting emotional Shorts.
---

# Emotional Football Story Writer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Consult [STORYTELLING_PLAYBOOK.md](../../../style-bibles/STORYTELLING_PLAYBOOK.md) and [EMOTIONAL_STORYTELLING_PLAYBOOK.md](../../../style-bibles/EMOTIONAL_STORYTELLING_PLAYBOOK.md).

## Activation Conditions
- Selected concept focuses on heart, underdog perseverance, friendship, locker-room loyalty, or redemption.

## Required Inputs
- Story theme or real-world inspiration (if any), target runtime (25–45s), and available characters in `assets/characters/`.

## Expected Outputs
- An emotional beat-sheet script in `episodes/<episode-slug>/story.md` emphasizing silent acting, micro-expressions, lighting shifts, and music/silence cues.

## Execution Procedure
1. Define the emotional arc in 4 stages: **Vulnerability/Stakes (0–5s)** → **Struggle/Setback** → **Human Connection / Turning Point** → **Bittersweet or Uplifting Payoff**.
2. Prioritize show-don't-tell visual beats (muddy boots, dropped captain's armband, rival helping a cramping opponent stand up, quiet nod from the coach).
3. Include explicit pauses (`[1.0s SILENCE]`) and music swell cues so emotion lands cleanly.
4. Keep total duration between 25–45 seconds with minimal spoken words.
5. Save script to `episodes/<episode-slug>/story.md`.

## Relevant Tools
- `read_file` — check existing character profiles and templates.
- `write_file` — write `story.md`.

## Quality Checks
- Emotional shift is legible from facial expressions and body posture alone.
- Payoff feels earned within 45s without rushed exposition.
- Real players/clubs, if referenced, are clearly framed respectfully or as fictionalized tribute.

## Failure Handling
- If the emotional turn feels abrupt in 30s, trim backstory to a single symbolic visual object (e.g., taped-up worn cleats) and focus on one relationship.

## Skill Dependencies
- Depends on: `viral-opportunity-strategist`, `football-fact-checker` (for tribute stories).
- Feeds into: `storyboard-director`, `football-audio-designer`, `audience-retention-analyst`.

## Football Animation Example
- **Premise:** Youth academy sub sits on the bench in pouring rain all season; in the final minute of a lost cup final, the tired veteran captain hands him his dry warm-up jacket and sends him on with a quiet pat on the crest.

## Output File Conventions
- Path: `episodes/<episode-slug>/story.md`

## Credit-Saving Instructions
- Reuse existing stadium/bench backgrounds and established character models to keep production focused on expressive acting.

## Selected emotional progression

For friendship, loyalty, farewell, setback, comeback, nostalgia, respect between rivals or an underdog achievement, identify what changes for the character. Tie each scene's emotion to a visible decision or gesture, then earn the last beat by transforming an earlier detail. Try silence before narration. Check that a new fan understands the stakes muted. Never manufacture private hardship, tragedy or quotes. Mark invented interactions clearly.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run story with relevant evidence IDs. Check 24 hours, 7 days, 30 days, history and evergreen contexts. Research each role via football-character-personality. Separate fan discussion from the incident. For new batches describe five different causal devices in mechanism and stop for selection.
