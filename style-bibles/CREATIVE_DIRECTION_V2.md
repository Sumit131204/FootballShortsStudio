> [V3 governs new work](CREATIVE_DIRECTION_V3.md). Prior creative defaults and example designs below are historical. Retain compatible technical, rights and review checks.

# Creative Direction V2 | Studio operating standard

Approved 24 December 2026. Applies to new work across hosts. [Local evidence](REFERENCE_ANALYSIS_V2.md) informs staging only. [Recording-first character design](CHARACTER_DESIGN_GUIDE.md) replaces all earlier character specifications and masters. Technical, rights and selection gates continue. No episode resumed.

## From event to five choices

Use [editorial intake](../templates/stories/editorial.md) and [batch schema](../templates/stories/report.md). Search a rolling seven-day window, broaden through 30 days for distinctive verified events. Date by occurrence in the recorded local timezone. Preserve publication date, URL, checked date and supporting detail. Separate a one-sentence fact from the clearly labelled fictional premise. No invented quotes attributed as real.

Extract the pressure behind the incident, such as fear of losing a place. Invent a world where that pressure has a visible rule. Ask what the player wants, who wants something incompatible and what each does that forces the next move. A hotel, school, shop, museum, airport, ceremony or imagined football institution is useful only if its rules affect the outcome. Change the mechanism as well as the venue across pitches. Use ensembles when each addition changes the situation.

Each pitch needs a legible first-frame question, motivation, an attempt, an escalating cost, a reversal or emotional choice and an earned final image. Plant a detail whose meaning changes. Remove speech and captions and retell the cause and effect from poses and objects. Rewrite if the premise collapses into a replay or chat. Compare setting, relationship, comedic mechanism, emotional tone and ending across the five and against history. Rank by written merit. Stop for explicit selection.

## Visual screenplay and shot contract

Only after selection, finalize the [written review](../templates/stories/creative.md). Plan each shot as a timed row with a unique scene_id. Copy the contiguous intervals into storyboard.json and asset_plan.json. Use the same shot IDs in production notes. Complete the board before commissioning, collecting or generating art.

|Decision|Required shot evidence|
|---|---|
|Clock and intent|Start inclusive, end exclusive, duration in seconds and 30 fps frames. What does the audience learn or feel now?|
|Staging|Vertical shot size, focal point, camera start and end, subject positions, height, angle, screen direction, eyeline target and negative space.|
|Performance|For each actor give intent, silhouette, gaze shift, expression drawing, body keys, passing pose, hold and response frames. Identify the action that causes the response.|
|World|Foreground occluder, playable middle plane, distant plane, horizon, light, palette and overscan. List prop owner, pivot, grip, depth switches, foot plants and release.|
|Reveal and edit|Hidden information, exact reveal frame, changed state, motivated transition frame and continuity into next shot. Include silence or timed music, SFX, speech and caption intent.|
|Mute review|Read first, contact and last poses in order. Could a viewer tell who wants what, why it changes and who notices? Record any missing reaction or misleading overlap.|

Use explicit absence where appropriate. Establish geography before breaking it. Cut on a look to the object, on action to contact or after a hold to a changed relationship. Avoid uniform coverage of two standing figures. Return unclear beats to writing before asset collection.

## Hybrid animation in HyperFrames

Use [drawing rules](CHARACTER_DESIGN_GUIDE.md), [world design](BACKGROUND_DESIGN_GUIDE.md) and [existing direction solver](../scripts/direction.py). Author parent-local transforms on the existing 540×960 logical stage. Use independent root motion and weight shift. Attach torso and thighs to pelvis, head and upper arms to torso, forearms to upper arms, hands to forearms, calves to thighs and feet to calves. Offset the art so the pivot sits at local zero. Keep attached layers at matching depth. Give nearer scenery stronger depth response than distant planes.

Use parent for fixed chains or owners entries with [owner, socket, grip] for pose-dependent joins and prop transfers. Supply anchors or pose_anchors, layers for front/back switches and contacts over real intervals. At a transfer match both grips before switching owner, then verify the released hand continues past contact. Check the soles and the prop on either side of each cut.

Map intention to gaze, then head, then weight. Stage load, passing pose, contact, overshoot and settle where appropriate. Offset the listener's reaction. Hold the most informative shape long enough to read and shorten dead time before the change. Use frame_events on aligned canvases for foreshortening, mouth or head substitutions, regrips, turns, compressed and extended shapes. Hide the replaced chain during whole-pose substitutions. Avoid stretching a face. Use a motivated pan, occlusion or cut to control when the audience learns the result.

[Compiler](../scripts/production.py) already samples transforms and camera moves, and [sprite tracks](../scripts/sprite_tracks.py) switch discretely. Use the hybrid_joint helper for socket-bound replacement tracks. Keep normal asset binding, fresh collector PASS, pilot review and Phase C gates. Uniform scale and planar rotation cannot supply anatomical bends, out-of-plane turns, convincing volume change or hidden surfaces. Draw these states. Anchor checks cannot see broken silhouettes or occlusion. No automatic inverse kinematics or quality gain from higher fps. No alternative engine required for this plan.

## Evidence-based review

|Controller key|Points|Question at the cited moment|
|---|---:|---|
|concept|20|Does the original story transform the fact and pay off its own rule?|
|hook|15|Does the opening visual create a specific question before explanation?|
|identity|15|Are design and likeness legible from silhouette and facial landmarks without a number?|
|impact|15|Does humor or emotional engagement arise from character choices and timing?|
|animation|15|Do acting, weight, gaze and contact communicate a change of intention?|
|cinema|10|Do compositions, reveals and edits direct attention coherently?|
|world|5|Do environments, lighting, scale and drawing belong together?|
|sound|5|Do sound and editing support the beat, including intentional quiet?|
|Total|100|Only with evidence in every category.|

Written pitches and selected scripts use concept, hook and impact only, out of 50. Judge the described opening and intended emotional logic. Never extrapolate to 100 or carry points forward. For produced work inspect the actual cut, replay muted, listen and check mobile framing. Record points, second and observation with deductions in quality.py. Missing evidence leaves the total unscored. No rating predicts viral performance. Existing identity inspection is an asset diagnostic. Rights, facts, technical and release gates remain independent.

Record feasibility separately from 0 (blocked) through 3 (known work remains) to 5 (verified resources and route), with evidence for assets, sources, time and technical risk. Never use ease to break a creative tie. Preserve older receipts under their original rubric.

## Current production boundary

The [organic direction](CHARACTER_DESIGN_GUIDE.md) is locked. No isolated style pilots. Validate performance only within selected story work after its shot contract.

## Implementation record

[Reference study](REFERENCE_ANALYSIS_V2.md) · [V1 validation baseline](../backups/creative-direction-v2/baseline/after_you_animation_test_10s.mp4) · [earlier ten-second test](../backups/creative-direction-v2/baseline/animation_test_v1.mp4) · [pre-edit backup](../backups/creative-direction-v2/pre-update.zip).

14 existing skills changed, 42 retained. Background design is shared by image-prompt-engineer and story-asset-collector under storyboard direction. Quality control stays with video-quality-reviewer, wf-quality-review and scripts/quality.py.

- [audience-retention-analyst](../.agents/skills/audience-retention-analyst/SKILL.md)
- [character-consistency-manager](../.agents/skills/character-consistency-manager/SKILL.md)
- [character-rigging-engineer](../.agents/skills/character-rigging-engineer/SKILL.md)
- [football-animation-director](../.agents/skills/football-animation-director/SKILL.md)
- [football-character-designer](../.agents/skills/football-character-designer/SKILL.md)
- [football-character-generator](../.agents/skills/football-character-generator/SKILL.md)
- [football-story-generator](../.agents/skills/football-story-generator/SKILL.md)
- [image-prompt-engineer](../.agents/skills/image-prompt-engineer/SKILL.md)
- [story-asset-collector](../.agents/skills/story-asset-collector/SKILL.md)
- [storyboard-director](../.agents/skills/storyboard-director/SKILL.md)
- [video-quality-reviewer](../.agents/skills/video-quality-reviewer/SKILL.md)
- [viral-opportunity-strategist](../.agents/skills/viral-opportunity-strategist/SKILL.md)
- [wf-quality-review](../.agents/skills/wf-quality-review/SKILL.md)
- [wf-storyboard-generation](../.agents/skills/wf-storyboard-generation/SKILL.md)

Shared caps live in scripts/story_batch.py. Storage rubric 3 identifies new V2 pitches because rubric 2 was already used before this change. The selected worksheet uses direction 2. Older scripts retain their historical receipt path. Use a fresh V2 form for a new production. Existing episodes were left in place.

Validation covers structural gates, isolated story ranking, missing-score handling and a two-joint chain through a pose swap. It does not verify new artwork, rendered motion, audience response or playback. The evaluation is editorial.

## Phase E 1.0

Use [acting and review](PHASE_E.md) for the shot contract, acting_beats, physical contact review and versioned learning after every pilot or completed Short.
