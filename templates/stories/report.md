# Batch fields

Apply [meme research](../../style-bibles/FOOTBALL_MEME_GUIDE.md) before development. Record meme_subjects, meme_ids, meme_decision, visible_cause, hold_reason and silent_payoff on every V3 pitch. Refresh after cast changes.

Use scripts/story_batch.py start, then edit the matching JSON files. Use ISO dates, direct HTTPS URLs and source IDs. Add notes for limitations and originality decisions. Each story requires these fields.

- title, category, incident (event ID), relevance, cast, hook (first two seconds)
- storyline (complete beginning, conflict, escalation and ending in paragraphs), scenes (ordered [end second, visual action] pairs from zero), fiction (label invented interactions and dialogue), exaggeration, payoff
- realism (leading 1–5 and justification), seconds (integer), requirements (cast/new, locations/backgrounds, props, expressions, actions, contact, dialogue and audio), difficulty, images (range), reuse
- New batches use storage rubric 3 (Creative Direction V3). Fill premise, motivation, interaction, escalation, turn and mute (a silent retelling). Make every interaction change the next action.
- score and reasons are parallel lists of three entries in order. Use concept and originality /20, proposed opening visual /15, humor or emotional logic /15. Rank descending /50. Keep feasibility as a separate integer 0-5 with requirements and blockers as evidence. No projected artwork, acting or sound points. Preserve historical rubric 1 and 2 records without rescoring.
- youtube (one preliminary title), appeal (why viewers might care)

For rubrics 2 and 3 include leads (distinct central real names from the event players list, including managers), fan_led (boolean), interaction (causal exchange), punchline (or final emotional beat), blockers and any duration_reason outside 25–40s. Use [] for fan leads. Require 4+ real-led, 3+ meaningful exchanges and at most one fan-led. Check variety manually. Each incident needs checked (ISO date) and evidence (source-supported detail). Reopen reports as directed by [editorial](editorial.md). Missing likeness inputs belong in blockers. Never deduct for them again elsewhere.

Fill recommendations with rank and reason per key. Review generates a Markdown report and comparison. Save the research and batch before review. Keep selected screenplay in the episode folder and link from selection metadata.
