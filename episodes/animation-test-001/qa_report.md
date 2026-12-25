# The Accidental Penalty Goal · demo review

**Fictional comedy, internal animation test.** The assigned ten seconds override the usual 20–45 second release target. Review covers the studio style guides and this render. The cached references provided general timing principles. No reference media was reused or reanalyzed.

## What to watch

| Time | Action and review |
| --- | --- |
| 0–2 s | Nico smirks and leans into the run. The distant keeper shifts and spreads his gloves. The first frame establishes both players and the ball. |
| 2–4 s | Arm swings, alternating knee lifts, ankle rotation, hip bounce and a change to determined eyes sell the approach. The front view compresses the distance travelled. Some steps skate against the stationary pitch. |
| 4–6 s | Wide eyes precede the accidental toe strike. The kick flash, body tilt, outstretched arm and landing shake make the slip readable. The fall ends on a braced arm, with little padding at the left edge. |
| 6–8 s | A cut to the goal follows the ball. The keeper dives left as the ball slows on the right. A short crowd dip precedes contact. The net flex and face punch-in give the miss its own beat. |
| 8–10 s | A hard cut skips the recovery. The same opening smirk returns with raised arms and confetti, suggesting that Nico planned it all along. |

## Visual assessment

HyperFrames captured per-frame CSS matrices on the existing transparent rig. The kit, number, colors, hair and facial landmarks come from the same Nico files throughout. The rig uses independent limb chains and three complete expression swaps. The face changes are intentionally abrupt. The provisional head ratio is inherited from Step 7.

Bold silhouettes, flat shading, anticipation, action cuts, short impact accents and a held reaction follow the studio guides. The stationary crowd, flat depth, frontal gait and two-state placeholder keeper are simpler than the target acting and staging. The keeper's legs share one sprite. The net deforms as a single unit. The rightmost ball and the celebrating hands enter the Shorts interface margin. No watermark or missing artwork appeared in the sampled frames.

For a release pass, add a three-quarter run and kick with planted foot constraints, a keeper with separate knee and hip controls, localized mesh deformation and extra framing room on both sides. Review on a phone with the platform controls visible.

## Sound and timing

The local noise and transient synthesis produces a stylized crowd, eight footfalls, a rubber skid, toe strike, landing thumps, net rustle, applause and whistles. The skidding cue begins at frame 124, the toe strike at 138, the fall at 148 and the net cue at 211. The mix dips just before the net cue. Checks use decoded samples and corresponding visual frames. Subjective sound realism awaits a listening pass.

[Rendering and credits](README.md) · [Preview samples](renders/preview.jpg)

## Export checks

FFprobe reported H.264 yuv420p at 30/1 FPS, 300 frames and 48 kHz stereo AAC in both files. Both streams start at zero and last 10.000 s. Preview measures 540 x 960 and final measures 1080 x 1920. Both decoded for visual sampling. The final also passed a full FFmpeg error-stop decode. Integrated loudness was -14.0 LUFS with a -1.8 dBTP true peak. Decoded audio energy rose on frames 124, 138, 148, 191 and 211 in both files. The kick and net flashes coincide with their cues. HyperFrames logged a nonblocking 404 during capture. All visible assets are embedded locally and present in the sampled images.

[Final frame samples](renders/v1.jpg)
