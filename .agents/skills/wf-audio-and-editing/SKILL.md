---
name: wf-audio-and-editing
description: >-
  Workflow for sound design, license checking, scene assembly, captioning,
  and low-res draft pacing cuts. Trigger via /wf-audio-and-editing or natural
  language.
---

# Workflow: Audio and Editing

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Apply the [cue guide](../../../style-bibles/SOUND_DIRECTION_V3.md).

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

## Steps
1. **Use matching catalogue SFX directly.** For unresolved assets only, run [copyright-and-licence-reviewer](../copyright-and-licence-reviewer/SKILL.md) before mixing.
2. **Build Soundscape:** Follow [football-audio-designer](../football-audio-designer/SKILL.md) to sync SFX (`±33ms`), crowd ambience, strategic silence, and normalized `premix.wav`.
3. **Assemble & Tighten Edit:** Follow [short-form-video-editor](../short-form-video-editor/SKILL.md) to assemble scenes, add safe-zone captions, and trim dead air to 20–45s.
4. **Draft Preview:** Render `renders/direction/draft.mp4` via [video-rendering-engineer](../video-rendering-engineer/SKILL.md) and run [audience-retention-analyst](../audience-retention-analyst/SKILL.md).

## Directed production

Use the shared animation_plan.json, collector audio_plan.json and rendered premix. Check sound-led cuts and deliberate silence on the decoded draft. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run sound before search. Review local candidates and incoming folders first. Fill gaps with authorized material or deliberate quiet. References never supply audio.

## Sound scouting
Run [football-sound-finder](../football-sound-finder/SKILL.md) before mixing. Reuse existing scouting work when the episode, picture timing and source hashes still match. Keep missing essential sounds open until resolved.

## Previously documented sound effects
Use the [reusable effects catalogue](../../../assets/audio/reusable_sfx.json) through sound_finder.py. Matching files with unchanged source records and hashes need no repeat licence review for inclusion in Shorts. Use the selected sound after checking fit and sync. Keep existing checks for changed, conflicting or uncovered material.
