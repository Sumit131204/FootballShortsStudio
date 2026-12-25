---
name: football-sound-finder
description: Find sound effects, ambience, original reaction sounds, music direction and deliberate quiet for football Shorts. Use for individual SFX requests, missing audio, or a selected storyboard before collection and mixing. Search the local library and verify episode-specific permissions first. Leave mix engineering to football-audio-designer.
---

# Football sound finder

## Activation Conditions
Use for a sound search or a selected Short. For research only, return recommendations and sources. Keep new pitches at the concept stage. Follow [studio rules](../../../AGENTS.md).

## Required Inputs
Use the user's stated effect or the selected story, board, acting beats and 30 fps shot clock. Retrieve [listening memory](../../../research/reference-intelligence/sound-design/MEMORY.md), [cue rules](../../../style-bibles/SOUND_DIRECTION_V3.md) and available episode permissions. Study observations are internal only.

## Expected Outputs
Return the foreground sound, support or deliberate quiet for each meaningful beat. Include the listener, reason, attack frame, tail, offset to verify, music entry or exit, candidates, evidence and unresolved gaps. Give the editor one preferred option after audition and a reason for declining any close alternative.

## Execution Procedure
1. For a single effect, run find with a concrete source and action. For a Short, read the chosen scenes without audio first. Mark changes in attention, location, weight transfer, contact, discovery and recovery. Give each important interaction a listener. Do not add a hit to every cut.
2. Run intent to see all 14 pressures. Pick by dramatic purpose. Compare the suggested treatment with another plausible study. Choose the less busy one when the face already explains the outcome. Start with dry effects. Decide between no score, reduced accompaniment and full quiet. Never transfer reference timings directly.
3. Run plan on the [scouting format](../../../templates/sound-finder/example.json). Include every necessary cue, split continuous beds around full quiet, and state what should decay over the cut. If a scene lacks sound by design, explicitly log its quiet interval. Follow the actual contact frame, allowing anticipation only for a stated reason.
4. Inspect matches using the [finder guide](../../../docs/SOUND_FINDER.md). Audition the attack and tail of authorized candidates. Check room size, material, intensity, duration and voice overlap. Confirm the first audible sample separately from file start. The finder checks the reusable effects catalogue automatically. Use its selected match after checking the sound.
5. For missing effects, search current public SFX catalogues using material, action, distance and duration. Verify each item's source page, terms, author and attribution with the licence reviewer. Prefer an authorized original foley recording where a catalogue result would mislead. Treat search results as leads. For score, use authorized local music or an original brief under studio rules. Never fetch protected music, reproduce a tune, extract a recording's audio, clone a voice or use real broadcast calls.
6. After review, send cleared choices to the collector. Mark unresolved essentials in MISSING_AUDIO.md. Check the listening result on phone mono, then with picture. Preserve successful and rejected choices using the guide's learning procedure.

## Relevant Tools
Use the studio interpreter with [sound_finder.py](../../../scripts/sound_finder.py), [audio_rights.py](../../../scripts/audio_rights.py), FFprobe and approved search tools. No automatic spending, downloading or publishing.

## Quality Checks
Use one foreground owner. Audible contact should be within one frame of the intended action. Check short transients, headroom, captions, reaction intelligibility, overlapping tails and the final decoded audio. A search match alone proves neither sync nor permission.

## Failure Handling
When no relevant verified source is available, report the gap, search terms and a fallback. If a cue is essential, leave it missing until resolved. Never replace a missing effect with an unrelated sound or pretend it was deliberate quiet.

## Skill Dependencies
[Reference intelligence](../football-reference-intelligence/SKILL.md), [licence review](../copyright-and-licence-reviewer/SKILL.md), [collection](../story-asset-collector/SKILL.md) and [audio design](../football-audio-designer/SKILL.md).

## Football Animation Example
A keeper hears the ball strike a post before seeing the rebound. Pick a short hollow ring, keep the roar behind it, then pull the bed down for the keeper's glance. A second ring needs a second visible strike.

## Output File Conventions
Store the brief in episodes/<slug>/audio/sound_request.json and findings in audio/sound_candidates.json. Keep the collector's audio_plan.json and the rights manifest separate. Reuse only episode-scoped approved files.

## Credit-Saving Instructions
Search the catalogue and cached listening notes first. Reuse by hash and scene fit. Search externally only for unresolved effects. Do not generate audio during scouting.

## Previously documented sound effects
Use the [reusable effects catalogue](../../../assets/audio/reusable_sfx.json) through sound_finder.py. Matching files with unchanged source records and hashes need no repeat licence review for inclusion in Shorts. Use the selected sound after checking fit and sync. Keep existing checks for changed, conflicting or uncovered material.
