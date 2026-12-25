---
name: football-audio-designer
description: >-
  Designs synchronized football soundscapes—crowd ambience, whistles, ball
  kicks, comedy SFX, emotional music, optional local TTS voices, and strategic
  silence—using properly licensed or original audio assets.
---

# Football Audio Designer

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Apply the [cue guide](../../../style-bibles/SOUND_DIRECTION_V3.md).

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Follow loudness, sync, and licensing rules in [AUDIO_AND_EDITING_GUIDE.md](../../../style-bibles/AUDIO_AND_EDITING_GUIDE.md).

## Activation Conditions
- Preparing audio beds, SFX timing, or optional fictional voice lines for a storyboarded Short.

## Required Inputs
- `episodes/<episode-slug>/storyboard.json`
- Available tracks/SFX in `assets/music/` and `assets/sound-effects/`
- Asset license manifest (to confirm commercial-safe audio)

## Expected Outputs
- Timestamped audio cue sheet (`episodes/<episode-slug>/audio/audio_plan.json`) and mixed master audio track (`episodes/<episode-slug>/audio/master_mix.wav` or `.aac`) aligned to 30 FPS video.

## Execution Procedure
1. Check `assets/music/` and `assets/sound-effects/` for existing licensed tracks before sourcing anything new; reuse matching catalogue SFX directly and route only new or unresolved sources to `copyright-and-licence-reviewer`.
2. Map layered tracks to storyboard timestamps:
   - Optional ambience only when location or distance matters.
   - **Action SFX:** referee whistle, leather ball thump, net swish, goalpost clang, comedic boing/record-scratch synced within `±1 frame` (`33ms`) of visual impact.
   - Map score entrances, withdrawal and deliberate quiet to thought or impact. No fixed pause.
   - **Optional Voices:** generate fictional character lines only via approved offline tools (e.g., Piper TTS with commercially cleared voice `MODEL_CARD`) or original vocal recordings—never unverified copyrighted clips.
3. Mix and normalize loudness via `ffmpeg` (`loudnorm` / `amix` / `adelay`), avoiding clipping (`peak <= -1.0 dBTP`).

## Relevant Tools
- `read_file` — read `storyboard.json` and license manifest.
- `run_command` — `ffmpeg` audio mixing, `adelay`, `volume`, `loudnorm`, `volumedetect`.
- `write_file` — save `audio_plan.json`.

## Quality Checks
- Peak audio never clips (`max_volume <= -1.0 dB`).
- Every SFX matches visual contact frame within `±33ms`.
- All audio entries must carry clearance for the requested use. Keep other uses separate.

## Failure Handling
- If a needed SFX is missing from `assets/sound-effects/`, synthesize clean procedural SFX (e.g., whistle tone, sub-bass thump via FFmpeg `sine`/`anoisesrc` or Python `NumPy`/`wave`) or request user-provided CC0 SFX.

## Skill Dependencies
- Depends on: `storyboard-director`, `copyright-and-licence-reviewer`.
- Feeds into: `short-form-video-editor`, `video-rendering-engineer`.

## Football Animation Example
- **Cue Plan:** `0.00s` crowd murmur (`-24dB`), `1.20s` boot kick thump (`adelay=1200`), `1.65s` *ALL AUDIO CUT* (`0.4s` silence), `2.05s` hollow goalpost *CLANG* + crowd collective *"OOOH!"* gasp.

## Output File Conventions
- `episodes/<episode-slug>/audio/audio_plan.json`
- `episodes/<episode-slug>/audio/master_mix.wav`

## Credit-Saving Instructions
- Reuse a curated library of 15–20 core football/comedy SFX in `assets/sound-effects/` across all episodes.

## Directed production

Own collected cue offsets, bus assignment, motivated silence and mix levels. Check decoded onset against contact and measure the AAC true peak. Record listening separately. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.


## Episode audio authorization

Record independently verified evidence, USER-VERIFIED AND APPROVED FOR EPISODE USE, UNVERIFIED and KNOWN USAGE RESTRICTION separately. Use scripts/audio_rights.py with audio/user_rights.json. Record filename, SHA-256, episode, scope and evidence, plus any known conflicts. Reuse existing applicable user confirmation for unchanged files in that episode. Independent verification is a separate claim. Never infer license terms, attribution, authors or URLs from a filename. Known conflicts take priority. Leave unverified files out until cleared. Do not carry a user approval into a new episode. List actual cues and reasons for unused files. Preserve the originals.

## C.1 acting and contact review

Use the episode authorization record for unchanged user-approved sources. Mark anticipation, first audible attack, physical contact, tail and silence. Duck competing beds, reuse the same alert when motivated and check the decoded mux. Record any difference between file start and audible onset. See [acting choices and motion review](../../../style-bibles/PHASE_E.md) and [timing template](../../../templates/stories/acting.json).

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run sound before search. Review local candidates and incoming folders first. Fill gaps with authorized material or deliberate quiet. References never supply audio.

## Sound discovery
Use [football-sound-finder](../football-sound-finder/SKILL.md) before choosing effects or music. Check its episode-specific candidates and quiet decisions against the shot clock. Audition selected catalogue matches and mix directly. Keep source records intact.

## Previously documented sound effects
Use the [reusable effects catalogue](../../../assets/audio/reusable_sfx.json) through sound_finder.py. Matching files with unchanged source records and hashes need no repeat licence review for inclusion in Shorts. Use the selected sound after checking fit and sync. Keep existing checks for changed, conflicting or uncovered material.
