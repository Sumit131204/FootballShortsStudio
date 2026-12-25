---
name: wf-story-generation
description: >-
  Workflow for drafting, fact-checking, and retention-auditing an original
  20-45s comedy, emotional, or dramatic football Short script. Trigger via
  /wf-story-generation or natural language.
---

# Workflow: Story Generation

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting.

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

Entry prerequisite for batch work is an explicit selection recorded by [football-story-generator](../football-story-generator/SKILL.md). Never auto-select or start production on an unselected batch.

## Steps
1. **Check Assets & Concept:** Confirm selected pitch and existing characters via [character-consistency-manager](../character-consistency-manager/SKILL.md).
2. **Draft rough beats:** Activate the matching writer skill:
   - Comedy/Parody → [football-comedy-writer](../football-comedy-writer/SKILL.md)
   - Emotional → [emotional-football-story-writer](../emotional-football-story-writer/SKILL.md)
   - Suspense/Rivalry → [dramatic-football-story-writer](../dramatic-football-story-writer/SKILL.md)
3. **Verify Real-World Claims:** Run [football-fact-checker](../football-fact-checker/SKILL.md) to verify dates/names and confirm parody labeling.
4. **Pre-Production Hook & Pacing Audit:** Run [audience-retention-analyst](../audience-retention-analyst/SKILL.md) on `episodes/<slug>/story.md` and tighten slow beats.
5. **Direct the chosen tone, finalize and update state:** Save `episodes/<slug>/story.md` and update `docs/PRODUCTION_STATE.md`.

## Creative screenplay optimizer

Use the [selected review contract](../../../templates/stories/creative.md) for the entire sequence above. Initialize only after explicit selection. Compare hooks and audit the rough beats before final comedy or emotional direction. Run the scorecard and finalize before boarding. Return the reviewed clock to the orchestrator. Never dispatch selection or collection from this step.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run story with relevant evidence IDs. Check 24 hours, 7 days, 30 days, history and evergreen contexts. Research each role via football-character-personality. Separate fan discussion from the incident. For new batches describe five different causal devices in mechanism and stop for selection.
