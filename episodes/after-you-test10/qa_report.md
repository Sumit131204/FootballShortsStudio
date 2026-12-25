# After You • isolated performance test

[10-second MP4](../../exports/validation/after_you_animation_test_10s.mp4) · [Sampled frames](review.png) · [Details](detail.png)

Scope is a fictional training-ground gag. This is a preview, with no approval for an episode or release. The Phase C fixture decision is BLOCKED by design. Unfilled ratings have no meaningful total. Technical preview checks passed. FFprobe and full decode confirmed 540 × 960 H.264 yuv420p, 30 fps, 300 frames, stereo AAC, both streams 10.000 s. Integrated loudness −14.36 LUFS and true peak −1.45 dBTP.

## Inputs and method

Scoped source check passed for 26 inputs by live story_assets.inspect, SHA-256 comparison and prior technical and review flags. See test_assets.json. The 260 px ball uses a local centre of (130,130) and sole at y 235. Original prop status and episode gate remain unchanged. Matching registered cutouts were reused from the supplied designs. cutout_and_slice.build_contact_sheet was used to map and inspect them. Test-only body masks clear the existing faces. No newly generated art or sound.

Both use turn_to_goal as a standing base, hesitate_freeze, step_back_a/b and whole alert, confused, nervous and shocked heads. Danny adds gesture_after_you and awkward. João's readied awkward head is unused. His confused and nervous heads face left independently of his shirt. The pose sheet has no reliable paired blink. The initial look is alert. The change to shock is a recoil and head tilt, without a full turn toward the departing ball.

One isolated reaction render informed one correction pass on framing, clearance and lower-leg mapping. HyperFrames rendered the full test once with CSS frame keys, sprite_tracks discrete head swaps, staggered boot lifts, a hip pivot, camera reframing, rolling ball rotation and depth ordering. Existing studio daylight, scuff, skid, swish and ding stems were edited locally. See cues.json for frame, source offset, duration, gain and pan after each stem name.

## Evidence and findings

Visual review used samples and detail crops. motion_audio.json measures optical flow in image regions for every adjacent pair in the decoded MP4 and compares decoded sound energy to cue frames. Camera movement contributes to flow. These measurements cannot certify planted feet or subjective timing. No real-time viewing, speaker listening or mobile playback check.

- 0–2 s. The approaching ball is clear. Faces and numbers stay distinct. Danny looks down first. João looks ahead, then toward Danny. Gaze is approximate.
- 2–4 s. Boot-region median 90th percentile motion rises from 0.35 to 4.59 px/frame. Scuff attacks occur on frames 71, 81, 91, 101 and 111, about one frame before intended contacts. The raised hands snap into place. João's outer fingertips are cut flat on step B and his boot has a flat lower edge. Some steps read as hops.
- 4–7 s. The bow and nervous fists are the clearest comic exchange. The bow swish starts at frame 129. White fill persists between legs in tight poses. The audio drops below the controller silence threshold at 6.19–6.82 s while the camera resets.
- 7–9 s. Shock starts with the skid at 7.03 s. Swish at 7.43 s. Rotating ball shrinks and passes into depth, largely hidden behind João around 8.07–8.40 s. Their eyes remain mostly forward.
- 9–10 s. A quick push-in and staggered side glances lead to a ding at frame 286 (9.53 s). The mirrored nervous expressions sell mutual blame but repeat an earlier expression.

Before longer production, clean enclosed gaps and restore fingertips and shoe edges from supplied sheets. Add passing poses with planted sole anchors and downward/away gaze keys. Review at speed with sound. Resolve the separate open-palm and interaction checks in the production workflow.
