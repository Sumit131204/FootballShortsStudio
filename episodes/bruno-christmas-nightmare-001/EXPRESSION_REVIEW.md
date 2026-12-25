# Christmas reaction validation · v2

**Passed for Bruno’s frontal reaction.** [Preview](../../exports/bruno_expression_test_preview.mp4) · [1080p test](../../exports/bruno_expression_test_v2.mp4) · [Decoded frames](renders/test_v2.jpg) · [Scene plan](asset_plan.json)

The 32-second v1 files are archived creative drafts and still show the old treatment. Only the six-second validation was rendered. The original episode audio, city, shot timings and camera transforms remain available. The test uses the last six seconds of the existing mix.

## Findings by scene

| Scene | Earlier implementation | Revised source and remaining needs |
| --- | --- | --- |
| Interview, 0–4 | scene.py stretched an ellipse of the smiling mouth over the original mouth | Whole face and blink. The answer is a gesture. No lip-sync claim |
| Ladder, 4–9 | Held frontal grin and tilt | Smile fades into confusion. A matching upward gaze is pending |
| Climb, 9–15 | Standing cutout with swinging limbs. face_fx added eyes, brows and a mouth from 12.6 s | Brace, reach and slip replace the entire standing rig. Inspect the new rung and sack contacts before release |
| Call, 15–21 | props.py placed eyes and mouth on the caller. Bruno remained smiling | Removed overlay. Caller still needs full replacement artwork and Bruno needs a card grip |
| Gift, 21–27 | Repeated standing pose and another face_fx shock from 25.78 s | Integrated glance, fading smile and jaw drop. Box handoff and lid poses remain pending |
| Reveal, 27–32 | Pupils moved over existing eyes and the camera enlarged the doubled face | Complete replacement heads and recoil. A dedicated Santa-directed gaze and sheepish Santa are pending |

## What was checked

The selected original is byte-identical to the permanent master. The test uses one visible illustrated head on a masked body. Open, half-closed, closed, half-open and open were inspected at frames 0, 24, 25, 27 and 28. Downward gaze, lost smile, confusion, startle, surprise and full shock were inspected through frame 179. The ears stay aligned while the jaw opens. No duplicated eyes, eyebrows, mouth patch or crossfade was visible. The final framing favors the face, with the arms extending outside the frame. This test validates the reaction, not a complete gift-opening hand rig.

FFprobe confirmed 180 frames, 6.000 seconds, 1080 × 1920, H.264 yuv420p, 30/1 FPS and 48 kHz stereo AAC. Full FFmpeg decode passed. Loudness measured −13.8 LUFS, peak −1.6 dBTP. HyperFrames logged a nonblocking 404. All tested artwork appeared in the output. [Creative assessment](../../assets/characters/bruno_fernandes/CHARACTER_GUIDE.md).

## Reproduce from the studio root

```powershell
.\.venv\Scripts\python.exe -B scripts/character_library.py plan episodes/bruno-christmas-nightmare-001/asset_plan.json
.\.venv\Scripts\python.exe -B episodes/bruno-christmas-nightmare-001/render.py --test
```

The first command lists work by actor. The second rebuilds preview then final validation only. For an individual size use --stage preview or --stage final with --test. New shot keys come from validation.json and asset_plan.json. Keep the fictional call draft separate from the intended Ronaldo appearance. The [source handoff](story.md) and explicit missing-state prompts in the plan are authoritative for remaining artwork.
