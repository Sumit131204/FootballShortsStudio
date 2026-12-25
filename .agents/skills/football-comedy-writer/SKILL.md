---
name: football-comedy-writer
description: >-
  Writes original 20-45s funny football parody stories driven by visual comedy,
  exaggerated reactions, misunderstandings, and punchlines with minimal dialogue.
  Use when scripting comedic animated football Shorts.
---

# Football Comedy Writer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Consult [STORYTELLING_PLAYBOOK.md](../../../style-bibles/STORYTELLING_PLAYBOOK.md) and [COMEDY_PLAYBOOK.md](../../../style-bibles/COMEDY_PLAYBOOK.md).

## Activation Conditions
- Concept selected for a comedic or parody football Short (20–45 seconds).
- User requests a funny script, gag beat sheet, or parody premise.

## Required Inputs
- Approved concept pitch or topic, target runtime (20–45s), and available cast from `assets/characters/`.

## Expected Outputs
- An episode story script in `episodes/<episode-slug>/story.md` with clear parody disclaimer, 0–3s visual hook, beat timings, minimal punchy dialogue/SFX cues, and twist punchline.

## Execution Procedure
1. Check `templates/` for story templates and `assets/characters/` for reusable characters.
2. Establish a 0–3s visual hook (instant misunderstanding, extreme facial expression, or revealing pose).
3. Structure 4–6 escalating visual beats (Setup → Misunderstanding/Escalation → False Resolution → Twist Punchline) totaling 20–45 seconds.
4. Cut unnecessary dialogue—replace exposition with exaggerated expressions, props (VAR monitor, red card, water bottle), and physical gags.
5. Add an explicit `[FICTIONAL PARODY]` tag distinguishing comedy from real-world events.

## Relevant Tools
- `read_file` — check templates and character roster.
- `write_file` — save `story.md` inside `episodes/<episode-slug>/`.

## Quality Checks
- Runtime fits strictly within 20–45 seconds at natural visual pacing.
- Works visually even on mute (expressions + physical comedy carry the joke).
- Clearly marked fictional parody; no defamatory factual claims.

## Failure Handling
- If a premise relies on heavy talking-head exposition, rewrite around a silent physical gag or single-word reaction.

## Skill Dependencies
- Depends on: `viral-opportunity-strategist` (or user prompt), `football-fact-checker` (if inspired by real match).
- Feeds into: `storyboard-director`, `audience-retention-analyst`.

## Football Animation Example
- **Premise:** Striker fakes an ankle injury for 15 seconds while peeking through fingers for the ref—only to realize the ref already blew full-time and everyone went to the locker room.
- **Punchline:** Striker sprints off the pitch faster than anyone, carrying the corner flag by mistake.

## Output File Conventions
- Path: `episodes/<episode-slug>/story.md`

## Credit-Saving Instructions
- Write a single tight beat-sheet script (under 350 words) before generating any visual assets.

## Football comedy direction

Identify a verified football frustration and what a fan expects. Choose an incident-specific mechanism from the [patterns](../../../style-bibles/CREATIVE_PATTERNS.md). Test rivalry banter, interview misdirection, transfer misunderstandings, awkward dressing-room silence, manager deadpan or a celebration interrupted by the actual rule. Make each repetition raise the cost. Ground exaggeration in believable behavior. Remove screaming, borrowed memes, obscure references and explanations after the laugh. Never imply actual private remarks or wrongdoing.

For every major joke complete one jokes row with time ranges from setup through final reaction. Link its payoff scene_id. In the corresponding timed scenes specify changes in face, gaze target, posture, framing, line in/out, silence, SFX onset and any music drop. Compare the line against a silent glance and keep the funnier version. End on recognition.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run story with relevant evidence IDs. Check 24 hours, 7 days, 30 days, history and evergreen contexts. Research each role via football-character-personality. Separate fan discussion from the incident. For new batches describe five different causal devices in mechanism and stop for selection.
