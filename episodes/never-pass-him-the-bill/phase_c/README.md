# Never Pass Him the Bill · character and interaction review

24 December 2026 • Story 4 • Pilot only • 300 frames at 30 fps

**Still drawings registered. Playback untested.** This package stops before video. Use [Phase B](../phase_b/README.md) for the sound edit and set. Its earlier character hold describes the state before these drawings. Keep the parent 30-second inventory separate.

![Three café moments](cafe.png)

## Assets

|Player|Seated master|Expression keys|Action drawings|Timing and contact information|
|---|---|---|---|---|
|Florian Wirtz|[Plate](../../../assets/characters/florian_wirtz_cafe_2026/master/front.png)|[9 heads](../../../assets/characters/florian_wirtz_cafe_2026/expressions.json)|[6 seated, 3 overhead](../../../assets/characters/florian_wirtz_cafe_2026/poses.json)|[Keys](../../../assets/characters/florian_wirtz_cafe_2026/rig/pilot.json) · [anchors](../../../assets/characters/florian_wirtz_cafe_2026/rig/rig.json)|
|Cody Gakpo|[Bottle](../../../assets/characters/cody_gakpo_cafe_2026/master/front.png)|[9 heads](../../../assets/characters/cody_gakpo_cafe_2026/expressions.json)|[6 seated, 5 overhead](../../../assets/characters/cody_gakpo_cafe_2026/poses.json)|[Keys](../../../assets/characters/cody_gakpo_cafe_2026/rig/pilot.json) · [anchors](../../../assets/characters/cody_gakpo_cafe_2026/rig/rig.json)|

[Masters together](masters.png) · [Whole heads](acting.png) · [Seated drawings](poses.png) · [Intermediate poses](bridges.png) · [Corrected payment grips](checkout.png) · [Registry](pilot_registry.json)

![Interaction and expression checks](contacts.png)

## What the stills establish

- [F12](T12.png) and [F18](T18.png) use the same oak seam. Wirtz holds the plate on the left. At contact the fork and pancakes replace the stack on the loaded plate. The empty plate stays beneath. Keep the hand artwork in front of the far shaker. The overhead insert uses a tighter crop to keep cuff ends outside frame.
- [F45](M45.png) brings the fork tip in front of Gakpo’s open mouth. [F70](M70.png) changes the plate underside, both wrists and Wirtz’s worried brow together. The offset of the bite head differs from the resting neck by 26 pixels. Preserve the tip overlay at (178,356) on the 600 × 760 canvas.
- [F102](M102.png) uses the existing server cuff. [F111](M111.png) moves the folder into both hands. The index finger lands on the cup and the card comes from the opposite pocket.
- [F156](T156.png) → [F171](T171.png) → [F180](T180.png) → [F188](T188.png). Gakpo braces on screen left and pays from screen right. Use trap, tap and pay in order. The original lower-right cell of hands.png has the wrong hand assignment and was excluded. No extra tick overlay over the paid image.
- [F205](G0.png), [F218](G1.png) and [F228](G2.png) hold the close-up crop. Uneven eyes collapse into the blink, then a full cheek pushes the lower lid. Keep 198–242 silent. [F254](M254.png) and [F289](M289.png) show the grasp and raised toast.
- Reference A informed spacing between fingers and objects. Reference B informed quiet space around the reaction. Wirtz’s tilted nose, fringe, small chin tufts and long ear line distinguish him from Gakpo’s high fade, square hairline, fuller beard and rounder nose. The exaggeration is an editorial likeness judgment. No independent recognition test.

## Assembly and limits

Use [the placement map](placements.json) and measured approximate active-arm pivots. Pose coordinates are in the unscaled image. Preserve the neck at (300,365), add the whole head at its recorded origin and change the complete drawing on each expression key. Keep the head hidden in overhead views. Use the color-matched torso and arm drawing together. Front strips contain exact café pixels. Anchor the waist at their top edge, allow the illustrated forearms and hands to cross it. Only one copy of each held object should be visible. The grip artwork includes the object during contact. Use free Phase B sprites in flight. Match the drawing’s size and angle at handoff, especially folder width and the pancake lift.

The 600 × 760 pose and 344 × 366 head libraries passed the local HyperFrames sprite loader for both identities. The separate overhead grips have different canvas sizes and use individual layers. The elbow changes are drawn replacements with joint landmarks. They are not separately articulated arm rigs. The timing files are preparation data, not a rendered composition. Still inspection cannot verify velocity, sliding at swaps, continuous grip, blink pace or sound sync. Check those during the next authorized pilot stage. No video score, animation approval or release clearance.

## Sources and rights

Both user-selected shared images opened in desktop Chrome on 24 December 2026. [Wirtz](https://www.uefa.com/uefachampionsleague/clubs/players/250139445--florian-wirtz/) was labeled 2025/26 and [Gakpo](https://www.uefa.com/uefachampionsleague/clubs/players/250096849--cody-gakpo/) 2026/27. Neither photo establishes exact grooming on match day. UEFA page credits, photographer and reuse rights not independently established. Portraits for internal likeness review only. No photos or third-party footage composited into the artwork. Keep supplied share URLs and checksums in the identity records. Confirm relevant user-uploaded source material before making public-figure animation. The current input was two shared links.

Original illustrations made with built-in OpenAI image generation and packed by local FFmpeg. Studio internal approval covers still assets only. No traced poses or brand marks. See [Phase B credits](../phase_b/licenses.md) for the environment, tools, recordings and music. No audio files changed.