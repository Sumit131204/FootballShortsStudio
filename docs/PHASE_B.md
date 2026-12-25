# Directing an episode in HyperFrames

Codex, Claude Code and Antigravity use the same JSON and local commands. One agent works through the stages. Start at [handoff](AGENT_HANDOFF.md). Keep research and the five proposals separate until explicit selection. Only the chosen episode proceeds through [creative review](../templates/stories/creative.md), screenplay, storyboard and [collection](../templates/stories/collection.md). The collector coordinates character generation. Supply likeness sources and actual clearance. Never substitute another subject or draw over a face.

## Who owns each decision

| Existing skill | Responsibility |
| --- | --- |
| football-animation-director | Direct performance, pose timing, weight, gaze, contact and settling |
| camera-and-motion-designer | Set the axis, shot, lens scale, margins and depth |
| football-audio-designer | Edit cleared stems, define pauses, balance and measure |
| character-consistency-manager | Maintain the [channel universe](../style-bibles/STYLE_BIBLE.md#channel-universe) and registry references |
| short-form-video-editor | Lock cuts, reaction frames, captions, loop and finish |

The orchestrator advances the episode. Rigging supplies pivots, character generation supplies registered replacements, and collection owns readiness. Specialist feedback returns to the current stage. Never recursively start another workflow.

## Stage contract

From the studio root in PowerShell use the commands below with the selected slug. Work in episodes/SLUG/animation_plan.json. Use the extended [template](../templates/characters/animation.json) for shape and [eight-second worked example](../exports/bruno_direction_v3/animation_plan.json) for exact keys. Only offline checks import the archived artwork adapter. A live plan resolves collector IDs, never arbitrary code. The compiler reruns selection, Phase A receipt, board alignment, rights and readiness on each live invocation. Fix missing IDs or source-only drawings in collection. Prepare aligned transparent raster layers first. Do not reference a drawing function as a sprite.

1. Check scene layout and thumbnails with `.venv/Scripts/python.exe -B scripts/production.py SLUG --shot 1 --guides --layout`. Inspect renders/direction/guides or shot-1/guides/composition/index.html. Layout writes HTML and continuity checks only.
2. Drop --layout for a 540×960 guide preview. Check a phone-sized frame and reposition the camera or captions. Drop --guides to inspect the clean shot.
3. Check the hardest contact and reaction. Use short isolated evidence before intake if needed. Attach decoded clips and the review context in collection. The live compiler never bypasses a failing gate.
4. Inspect adjacent frames at every blink, gaze change, grip, plant, mouth pause and edit. Confirm identity, screen direction, timing, emotion and motivation at speed. Check dialogue on phone speakers. Log observations by time and distinguish frame review, playback and measurements.
5. Omit --shot for the complete low-resolution preview. Inspect renders/direction/draft.mp4, continuity.json, validation.json and the resolved animation_plan.json. Recheck overlays, final loop, levels, mono intelligibility, contact and source rights. Compare with the board.
6. Change only affected keys. Rebuild just the affected shot during iteration. Reassemble the clean draft when locked. Run the [Phase C controller](PHASE_C.md) to generate review.json next to render.json with the current stamp, decision and evidence digest. Approval here records internal QA. A stale stamp blocks final rendering.
7. `.venv/Scripts/python.exe -B scripts/production.py SLUG --final --version 1` uses HyperFrames portrait rendering with one worker and local FFmpeg. Use a fresh version. Inspect the 1080×1920 export and probe again before release. No publishing action is implied.

## One editable timeline

Use absolute integer frames at 30 fps with exclusive ends. Normal duration is 30–45 s, shorter when the beat earns it. Keep output plans together to prevent drifting copies. Store performance, tracks, contacts, camera (including edits), effects and captions in the plan. Audio, timed interactions and creative scenes are compiled from the live package. Keep props in tracks. IDs are unique across scenes. Use scene-specific IDs when reusing an actor. Set scene on every live track. Camera intervals cover the whole clock.

- Performance rows use scene and actor plus intention, emotion, focus, gaze, expression, posture, hands, weight, timing, intensity, relationship and objects. Direction must explain a change of attention. For serious beats hold the eyes, breathe once, ease posture and leave space for a quiet release. For comedy cue a glance, let the audience read, freeze, then change the face before the hands. Translate each Phase A joke into beats keyed by scene, e.g. `{"C":{"pause":[780,810],"reaction":810,"mute":true}}`. Place a real pose, expression or cut at that frame. Use another short look back for a double take only when justified.
- Every motion key is [frame,x,y,uniform scale,clockwise degrees,incoming curve,arc height]. The last two are optional. Use linear for travel, in or impact for gravity, out for braking, smooth for slow turns, anticipate before launch, recoil at impact, follow on sleeves and settle after overshoot. Repeat a value to pause. Keep silhouettes solid. Squash or stretch props with a separate compressed drawing, preserving volume. Never scale face axes independently. Seed idle as [seed,start,end,amount] on upper-body or secondary layers only. Use small amounts in local pixels and stagger seeds. Stop idle for stillness. Hair and cloth need separate approved layers.
- Parent transforms are local. Specify size [w,h], offset relative to pivot, z and optional polygon mask. Use frame_events starting at zero for static set layers and prop swaps. Live actor tracks use actor and sequence equal to action_sequence or expression_sequence. The compiler reads state IDs and bindings directly. A headless action track must be a checked cleared plate. Set mode full_head and cleared_base to its ID on the aligned replacement. For integrated full drawings bind both scene sequences to the same pose series and render it once through action_sequence. Never combine intact heads. Blinks, speaking, gaze and emotional intermediates share one discrete state stream. Aim eyes at speaker, addressee, object or travel target according to camera angle. Reserve direct address for deliberate fourth-wall beats. No approved state means return to collection.
- Use direction.action_keys(action,start,states,pace) when boarding. Pick one of [19 timing patterns](../animation-presets/actions.json) and supply start, load, primary, follow and recovery drawings. Put resulting keys in asset_plan before collection, then set phases on the action track to those five frames. Insert passing positions for longer moves. Alternate feet for strides, plant the support boot through a kick, transfer weight before a climb, clear elbows before an embrace. Do not slide a single drawing. Patterns supply timing only.
- Use local anchors keyed by name or pose_anchors by sprite ID. Collector anchors override those coordinates. A contact is `{"id":"plant","a":["runner","heel"],"b":[210,810],"start":3,"end":9,"tolerance":1}`. Either endpoint can be another layer anchor. Use both hands for a handoff check on the switch frame. Supply contacts and optional ownership per track ID in the collector interaction job. Example owners on a box are `[[0,["giver","hand","grip"]],[38,["receiver","hand","grip"]],[66,null]]`. Match the free world key to the release point, then animate a gravity arc. Keep relative scale and angle correct for each parent. Use layers as [frame,z] pairs for foreground hands, pass-behind and reveal. Verify hand-to-hand, boot-to-ball and actor contact visually as well as numerically.
- Camera x,y put a world point at stage center. Use depth near 0 for a distant plate, 1 for actors and attached props, slightly above 1 for passing foreground. Overscan backgrounds for pans. Choose establishing or wide for geography, medium or two for gestures and contact, close or extreme for emotion, shoulder or pov for eyelines, reveal for an object, reaction for reversal, tracking for travel. Supply why and continuity with axis, gaze, actor order, movement, scale, prop, light and set. Explain changes in bridge. Hard, match, action, reaction, sound and loop are straight switches with authored matching poses or leading audio. Fade ramps in from the stage color. Check crop and direction across every cut.
- Caption rows need start, end, text and optional y. Use simple English, one line, verified spelling, scores, names, dates and league position. Avoid faces and contact. Adjust safe with the same keys as STYLE_CONFIG.safe_zones_1080x1920. These are guides, not fixed platform measurements. Effects take start, end, kind, xy and optional target track origin. Available kinds are lines, impact, sweat, tear, dust, trail, celebrate and emphasis. Use only one motivated accent. No effects as substitute features.
- Collector audio cues retain scene and source ID. Use seconds for start, end, offset and fade, dB for db and a bus of dialogue, music, ambience, movement, object, comedy, emotion or transition. Explicit silence uses id silence. Use speaker_track for visible dialogue, closed IDs on that track and optional pauses in absolute frames on the cue. Align approved whole-head speech states to words. Never clone real people. Sound leads begin in the preceding scene. Balance buses via mix with bus gains, lufs and peak. Music ducks under speech. Inspect the premix, decoded AAC true peak and sample clipping. A target can differ from measured loudness on sparse transients. Do not push levels at the expense of headroom.

## Recovery

Run `.venv/Scripts/python.exe -B -m unittest discover -s scripts` and `.venv/Scripts/python.exe -B scripts/validate_studio_architecture.py`. Use the archived MP4 for inspection. The production command accepts selected episodes only. See [validation and remaining limits](../exports/bruno_direction_v3/ANIMATION_REVIEW.md).

## Installation record

The audit found an existing HyperFrames 0.10.67 CLI and Chrome path, a 540-stage HTML/CSS composition with portrait scaling, sprite_tracks for discrete aligned states, the penalty_motion curve library, a character registry and storyboard clock, collector dependencies, Phase A beats, a fixed Christmas mix and v2 reaction. The cached reference summary informed contrast, layered staging and reaction timing. No new downloads or plugins. The older episode-specific cuts and sound offsets remain intact. Phase B adds reusable direction and a live adapter above those contracts.

| Change | Workspace files |
| --- | --- |
| New runtime | scripts/direction.py, scripts/production.py, scripts/studio_mix.py, animation-presets/actions.json |
| Extended runtime and checks | scripts/sprite_tracks.py, scripts/test_story_assets.py, scripts/validate_studio_architecture.py, new scripts/test_production.py |
| Schema and style | templates/characters/animation.json, style-bibles/STYLE_BIBLE.md |
| Documentation | docs/PHASE_B.md, docs/PRODUCTION_WORKFLOW.md, docs/PRODUCTION_STATE.md, docs/SKILL_ARCHITECTURE.md, docs/AGENT_HANDOFF.md |
| Skill files | .agents/skills/<name>/SKILL.md for the 15 existing names in the [handoff](AGENT_HANDOFF.md#phase-b--installed-for-codex-claude-code-and-antigravity) |
| Test and evidence | scripts/phase_b_testshot.py supplies the offline fixture. exports/bruno_direction_v3/ contains the MP4, silent preview, premix, composition, shot-2 guide layout, animation_plan.json, continuity.json, validation.json, blink.jpg, strip.jpg, previous.jpg, LICENSES.md and ANIMATION_REVIEW.md |
| Prior versions | backups/phase-b-v3/ contains the pre-edit skill, documentation, script and template snapshots |

## Completion report

Phase B is complete for reusable studio tools. The production command now takes every episode through the selected package and writes drafts under that episode. The offline fixture supplies the legacy artwork to tests only. Its saved evidence lives in [exports/bruno_direction_v3](../exports/bruno_direction_v3/ANIMATION_REVIEW.md). The original episode and its assets are archived. The five options await instructions.

| Capability | Evidence and scope |
| --- | --- |
| Motion | All 19 timing presets ran through the solver. Each new character supplies its own aligned poses and anchors. |
| Physical interaction | The insert checked a planted foot and lid release. A numerical test covered handoff, release, drift and dependency cycles. A visible two-person handoff still needs shot-specific review when a future story calls for it. |
| Camera | The insert cuts from wide staging to a close reaction. Tests checked guide layout and rejected an unexplained axis change. |
| Expressions | Nine registered frontal states cover gaze, blink and reaction. Synthetic dialogue keys exercise mouth closure during pauses. |
| Audio | Eight buses share the picture clock. The archived effects mix measured -15.26 LUFS and -3.17 dBTP. Decoded checks covered three cues and a quiet hold. An earlier routing check used foley to exercise ducking. Speech performance and speaker playback remain unverified. |

The architecture validator passed all checks across 30 specialized skills, 12 workflows, 42 unique names and 225 relative links. Nine offline tests passed, including a temporary fictional package that exercised live binding and rejected stale material. Review used the existing 240-frame preview and recorded frame inspections. Full episode delivery and execution on other hosts remain untested. Validation is closed.

## Source readiness for an assistant-created public-figure animation

Run `.venv/Scripts/python.exe scripts/production.py EPISODE --check-phase B` before recording Phase B complete. For non-fictional cast this command builds a verified artwork ZIP under exports, writes phase_b/source_package.json and stops if archived hashes differ. Keep source_package in handoff.json as a plain versioned ZIP filename if a specific name is required. Never overwrite an older differing package.

Keep the [source receipt](../scripts/phase_b_sources.py) with the handoff. Local availability means the recorded PNGs exist and match. Candidate means studio art pending general registration. Document the actual approval and scope in art_decision independently. The OpenAI assistant needs relevant user-uploaded material to animate public figures even with local tools. HyperFrames itself reads local files. A local ZIP alone supplies no user-upload evidence. After receiving the attachment, record user_attachment with filename, episode-relative archive and sha256, then rerun B. Compare the supplied sheets or cutouts against every applicable entry. Preserve the originals and never infer an upload from the presence of a file.

The [direct preview collector](../scripts/direct_preview.py) covers a user-selected 40-second screenplay with private 540 × 960 scope, registered cast, verified supplied sheets and inspected pilot and contact tests. Run scripts/story_assets.py EPISODE --direct-preview against collection.json. This receipt is limited to that review. Preserve the separate selection, standard production and release checks for numbered work and finals.
