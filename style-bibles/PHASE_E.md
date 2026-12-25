> [V3 governs new work](CREATIVE_DIRECTION_V3.md). Prior creative defaults and example designs below are historical. Retain compatible technical, rights and review checks.

# Phase E 1.0 | Acting, staging and review

Preserve Creative Direction V2 and its shot contract. Use the dated roster and the scene plan first. Keep individual asymmetry, unequal eyes, irregular ink, expressive brows, kit, silhouette and illustrated light. Match landmarks and gaze against the approved master before registering any new complete drawing with its source, period, intensity, action, anchors, scene and inspection evidence. Make only missing story states. Never rebuild the roster for vocabulary coverage.

## Choose by intention

Use the following as alternatives. Each can be subtle (eyes or breath), moderate (clear change of face and posture), or exaggerated (one readable silhouette change with recovery). Adjust the actor's characteristic asymmetry instead of scaling eyes mechanically.

|Need|Available choices|Possible physical evidence|
|---|---|---|
|Receive information|Neutral, relaxed, listening, observing, curiosity, concentration, thinking|Settle weight, find target, hold chin|
|Test what happened|Hesitation, uncertainty, mild confusion, extreme confusion, suspicion, sideways glance, disbelief|Arrest a reach, shift eyes ahead of head|
|Update belief|Realization, mild surprise, extreme shock|Let focus return to the clue, stop mid-action|
|Hide intent|Innocent smile, mischievous smile, smug confidence, fake innocence, suppressed laughter, sarcasm, deadpan|One mouth corner lifts while hands stay busy|
|Release|Genuine laughter, relief, pride, excitement|Let shoulders release after recognition|
|Social discomfort|Awkwardness, embarrassment, nervousness, regret, sympathy|Break gaze or cautiously re-establish it|
|Resist or withdraw|Irritation, restrained anger, frustration, disappointment, sadness, exhaustion|Plant a hand, set jaw or let shoulders sink|
|Physical business|Chewing, swallowing, sighing|Keep food mass continuous, close jaw before withdrawal, settle throat or chest|

## Board and animate

Copy [the acting example](../templates/stories/acting.json) into animation_plan.json alongside existing scene beats. Keep acting_beats distinct from beats. Use absolute zero-based 30 fps frames. Reaction onset = trigger_frame + delay. The transition includes head or body settling and may start with a discrete drawing. Hold follows transition, ending exclusively. Zero transition means an intentional snap. Record off-screen time and visible intervals in the shot contract. Carry the state through a cut unless a new cause intervenes.

For every character, identify what happened, what they know now, what they want, the fictional personality and relationship, stakes, prior state, single dominant state and why it changes. Block head, gaze target, body, intensity and registered drawing. A compatible secondary needs support_reason. Stagger different responses. Record synchrony_reason on the later row only for a planned shared gag. A blink is a drawing change inside a thought. Avoid touring the expression library.

Try 0.2–0.5 s for a subtle response, 0.2–0.6 s for a transition, 0.3–0.8 s for a thought, 0.5–1.5 s for a key hold. Let the scene determine comic extremes. Check rhythm muted. Let listeners, suspicion, confrontation, realization and awkward or deadpan beats go still. Choose anticipation, an eye lead, a small tilt, blink, eased settle, recovery or intermittent breathing only where motivated. Skip needless intermediate poses. No looping bounce, swivel or duplicate features. Swap aligned whole heads on cleared bases, never morph identity.

Anchor pelvis to seat, shoulder to torso, elbow to upper arm, hand to wrist, and grip to prop via direction.hybrid_joint. Plot anticipation, resistance at contact, transfer, braking and follow-through. Use pose-specific sockets and continuous angles, match grip before release, test contact intervals and stop foot or seat drift. Inspect fingers, occlusion and weight at contact ±1 frame. Replace a pose when perspective, finger closure, bending or hidden surfaces defeat articulation. For food, follow tines through press, lift, mouth, jaw closure, empty withdrawal, chew and swallow or motivate a cutaway. Keep eyelines and individual posture stable.

## Review before final and on the delivered cut

1. Run direction.solve and quality.review with acting_beats. For isolated pilots run direction.audit_acting and the Phase C fixture procedure. Compare drawing events to rendered frames. Treat three changes within 21 frames, short important holds, synchronized starts, idle loops and cue offsets as review prompts. Document exceptions and timecodes in acting_review. A blink can legitimately trip the warning. For sync_frames pair actual visual contact with intended audio onset in frames. Verify decoded audio separately.
2. Inspect whole heads, no double features, hairline, jaw, pupils, neck and kit across swaps. Check hands, elbows, grip shadows, weight, food continuity, chair anchors and prop paths. Record a time and owner for each defect.
3. At phone size, identify the subject before reading text. Eliminate unused headroom where it costs a clue. Keep a café or pitch landmark across close-ups. Cut on changed information. Test whether the pause lets viewers infer the joke before its answer. Compare muted frames and continuous play when available. Listen for early hits, music masking, unnecessary cues and the length of quiet. Record missing evidence. Automation cannot judge sincerity or comic timing.
4. After each pilot and finished Short append to the [versioned improvement log](../docs/PRODUCTION_IMPROVEMENTS.md). Update both handoffs. Keep the eight-category evidence rubric and separate feasibility. Preserve release and rights gates.

## C.1 · Choosing one reaction

Start with what the actor knew before the trigger and what has changed. Choose one intention. Write the trigger frame, delay, passing action, most readable drawing, hold interval and release cue. The ranges below describe alternatives, never a sequence to run through. Keep the actor's existing asymmetric ink, gaze and characteristic proportions. Favor a complete aligned head for changed expression. When the mouth shape is missing, use a complete intermediate drawing if essential. Never fade faces together. A physical action can express the same intent throughout a beat.

For a competitive striker, pride might open the chest before a large landing. For a relaxed scorer, it might move one cheek while the drinking hand stays level. The keeper can concede by losing height rather than changing expression. Compare at phone size and read the scene without sound. Use stillness when the eyes already answer the question.

|Choice|Trigger|Low to high intensity|Face|Body|Transition and recovery|Common misuse|
|---|---|---|---|---|---|---|
|Genuine happiness|Shared success|Warm to delighted|Cheek lifts into uneven grin|Open stance|Recognize, exhale, share look|Instant fixed smile|
|Pride|Earned achievement|Private to triumphant|Chin high, pleased lids|Expand ribs|Gather weight, lift, settle|Mistaking smugness for pride|
|Excitement|Goal imminent|Alert to explosive|Focused eyes, opening jaw|Forward load|Inhale before launch, land|Constant bouncing|
|Smug satisfaction|Prediction comes true|Knowing to boastful|One mouth corner rises|Lean back|Check witness, then hold|Both brows wagging|
|Mischievous amusement|Private trick works|Hint to grin|Side glance, cheek crease|Quiet shoulders|Look away after success|Telegraphing trick early|
|Suppressed laughter|Cannot laugh openly|Tight lip to near break|Pressed lips, pinched eye|Held ribs|Catch breath, leak it out|Endless shaking|
|Relief|Threat passes|Release to collapse|Lids soften|Shoulders drop|Wait for proof, exhale|Celebrating before proof|
|Playful confidence|Easy challenge|Ease to flourish|Crooked smile|Loose supporting hip|Small action, long rest|Busy victory routine|
|Fake enthusiasm|Social obligation|Polite to forced|Smile outlasts eyes|Stiff clap|Late start, early stop|Reading as sincere joy|
|Curiosity|New clue|Interest to inspection|One brow leads|Incline neck|Eyes lead head, focus|Big surprise|
|Confusion|Contradictory signal|Puzzle to bewilderment|One lid narrows|Head cants|Pause, compare, seek|Multiple instant flips|
|Suspicion|Unreliable clue|Doubt to scrutiny|Lower far brow|Pull chin in|Fix gaze before lean|Premature anger|
|Disbelief|Impossible result|Double take to stunned|Held gaze, loose jaw|Freeze hands|Recheck, then settle|Stacking anger and sadness|
|Recognition|Clues match|Glimmer to certainty|Eyes lock|Chin lifts|Stop searching, commit|Adding shock to every reveal|
|Concentration|Precision task|Attention to tunnel focus|Narrow targeted gaze|Brace trunk|Settle before action|Unmotivated scowl|
|Hesitation|Risk appears|Check to abort|Gaze splits once|Weight held back|Interrupt reach, decide|Repeated dithering|
|Awkward realization|Mistake understood|Wince to mortification|Smile dies unevenly|Tuck elbows|Look at witness, withdraw|Sudden panic|
|Side-eye|Doubt about someone|Flick to pointed stare|Pupils lead while chin stays|Torso still|Delay, hold, return|Moving whole head first|
|Nervous anticipation|Outcome pending|Tension to dread|Tight jaw|High shoulders|Gather breath, release on news|Random tremor|
|Mild annoyance|Small interruption|Irritation to reproach|Lower lid tightens|Pause task|Look, resume slowly|Full rage|
|Restrained anger|Provocation under scrutiny|Tension to near outburst|Set jaw|Elbows locked|Inhale, contain, turn|Teeth and fists always|
|Frustration|Repeated failure|Impatience to despair|Pinched bridge|Effort collapses|Attempt, stop, reset|No prior attempt|
|Jealousy|Rival rewarded|Envy to resentment|Smile thins|Angle toward prize|Compare then withdraw|Generic villain sneer|
|Embarrassment|Public error|Sheepish to hiding|Gaze down|Fold inward|Notice witness, avert|Broad smile without context|
|Disappointment|Hope lost|Deflated to crushed|Mouth corners slack|Chest sinks|Wait for verdict, release|Sudden tears|
|Competitive determination|New target|Resolve to all-out effort|Focused eyes, set lip|Shift onto lead foot|Plant before drive|Constant anger|
|Exhaustion|Accumulated effort|Winded to spent|Heavy lids, loose mouth|Hands brace knees|Longer recovery each time|Same bounce loop|
|Resignation|Futile struggle|Acceptance to surrender|Flat gaze|Hands release|Pause, let go, leave|Immediate quit|
|Deadpan irritation|Same joke returns|Dry to exasperated|Closed mouth, lifted gaze|Arms hang|Settle once and hold|Blink loop on payoff|
|Helplessness|No remaining option|Lost to overwhelmed|Unfocused brow|Palms slack|Seek help, stop|Frantic gesture pileup|
|Startle|Sudden alert|Catch to jolt|Lids snap open|Short recoil|Interrupt, orient, settle|Long shock hold|
|Flinch|Incoming threat|Squint to duck|Near eye closes first|Shield shoulder|Brace, recoil, peek|Recoil after threat passes|
|Gasp|Unexpected stakes|Intake to open shock|Lips part|Ribs lift|Inhale, suspend, release|Sustained shout shape|
|Sigh|Inevitable outcome|Small breath to deflation|Soft jaw|Chest empties|Inhale then longer release|Sound before posture|
|Eye roll|Repeated irritation|Glance to appeal upward|Gaze rises|Chin follows late|Stop at target|Orbiting pupils|
|Facepalm|Own obvious error|Brow touch to cover|Eyes close on approach|Elbow rises|Reach, contact, slump|Hand through face|
|Shoulder shrug|No answer|One shoulder to both palms|Unequal brows|Brief shoulder rise|Hold, lower unevenly|Continuous bob|
|Nervous swallow|Pressure peaks|Catch to gulp|Lip seal|Throat tightens|Breath stops, resumes|Moving entire head|
|Heavy breathing|Run or strain|Pant to heave|Jaw slack|Ribs lead shoulders|Uneven cycles taper|Pulsing whole drawing|
|Slumped posture|Energy gone|Sag to fold|Eyes fall|Spine rounds over hips|Support before collapse|Floating hips|

## Motion and camera review

Keep the prop and grip on the same chain until release. Anchor a planted sole while the hip travels. Check the drawing before, on and after each strike, including alpha padding and foreground occlusion. Measure stationary balls until contact. Describe incoming passes separately. Key net recoil after impact. Align the cue to the audible attack, including any trimmed source offset. Repeat a notification only when its meaning changes. Review the quiet beat after it.

Cut only when the viewer needs different information. Establish the goal side, move to the plant for effort, return wide for the trajectory, then see who noticed. Use a matching view to compare and change it when the joke escalates. Protect the payoff from a forced loop. Run direction.audit_refinement with the template and the solved poses, then inspect cuts, supports, silhouettes, grip changes and facial rhythm in the actual movie. An empty warning list cannot establish natural acting.
