# One more assist · pilot asset report

24 December 2026 · Story 4 · 300 frames at 30 fps · **Set, props and audio delivered. Player production on hold.** No video made. This inventory is specific to [pilot.md](../pilot.md). The parent episode's 900-frame dry run remains historical.

![M, T and G](cafe.png)

|Angle|Ready material|Placement|
|---|---|---|
|M seated|[Master](../../../assets/backgrounds/bill_pilot/master.png) · [9:16](../../../assets/backgrounds/bill_pilot/M.png) · [front](../../../assets/backgrounds/bill_pilot/M_front.png)|837 × 1488 crop. Seat centres x .20 and .80. Lean faces inward to .28 and .70. Keep eyes at y .35–.42 and elbows on wood at .69–.77.|
|T straight down|[9:16](../../../assets/backgrounds/bill_pilot/T.png)|936 × 1664. Hand-drawn overhead derived from master. x .50 seam. Use identical frame for opening and bill. Near shaker drawn in front of crossing arms.|
|G reaction|[9:16](../../../assets/backgrounds/bill_pilot/G.png) · [front](../../../assets/backgrounds/bill_pilot/G_front.png)|720 × 1280. Exact right-chair crop from master enlarged from 504 × 896. Seat centre x .50. Nose faces left. Keep y .42 clear for eyes. No extra push-in.|

## Prop registration

![Twenty transparent sprites shown on cream](props.png)

[Individual RGBA PNGs and original sheets](../../../assets/props/bill_pilot/) · [sizes and crop coordinates](registration.json) · [pilot shot bindings](pilot_assets.json)

Layer order is room, seated bodies, matching foreground crop, rear forearms, objects, front fingers. Place M front at (0,984) and G at (0,1021) in native view pixels. These are full-width opaque table strips. Keep torso masks inside chair bounds. No separate T mask needed. Light falls from upper left. Preserve free edges around fingertips and add contact shadows only at staging. Files have transparent margins. Size by visible silhouette.

- **F0–44** On T use 20.8 px/cm. Shakers diameter 83 px at (468,495) and (468,1077), inner gap 499 px. Plate diameter 395 px leaves 52 px per side. Start centre (205,786), move to (488,786), then pull back. Stack width 175 px. Guide fork by teal handle, pin behind butter with tips at 18, carry stack from 23. Use T_nozzle for a standing bottle, reserve T_ketchup for a tilted carry.
- **F45–95** M plate width ~162 px, grip left rim, swap to underside at peak tilt. Fork horizontal on return. M coffee width ~85 px, shaker 34 px repeated twice. Bottle height 169 px. Thumb and fingers on opposite sides of waist. No menu, toast or crumb in the pilot.
- **F96–140** Server cuff enters from lower left cropped at elbow. Match thumb at (.85,.51) of sprite to folder corner. Release by 102. Keep card separate from cup. Slide plate away toward W.
- **F141–197** T folder width 250 px on the same centre line. Right fingertips brake outside right edge. Blue card width 176 px touches lower keypad at 180. Expose both receipt icons and place paid disk diameter 36 px at (.75,.34) of folder by 188. Hold to cut.
- **F198–242** G close stays still. Attention moves along the lower edge then toward W. No extra receipt tilt for this shorter edit.
- **F243–299** Register M_squeeze to M_ketchup cap centre and base, match displayed height. M_card near 74 px wide in G left hand, clear against dark overshirt. Hold both silhouettes ten frames.

## Listen

[Ten-second mix](pilot_mix.wav) · [AAC](pilot_mix.m4a) · [music edit](music.wav) · [foley](foley.wav) · [room](room.wav) · [original supplied MP3](../../../assets/music/its_mouse_business_supplied.mp3) · [cue list](cues.json) · [reproducible edit](edit_audio.py)

Music enters at 55, dips for the folder and cup, rises on card reveal and clears by 156. The scanner response at 188 stands alone before frame 198. All PCM stems are silent through 242. Room returns at 243 and the single rubber squeak lands at 267. Only the supplied track was available to audition. The other two shortlisted tracks remain metadata comparisons. The opening phrase leaves the confirmation clear of the high bells.

## Inspection

- Checked both original recordings and approved technique examples. A's separated silhouettes inform the clear passing lane. B's repeated architectural cues informed the identical right chair and arch. The hand-inked contour variation and warm shadow blocks survive the vertical crop. G has less native detail than M. The full master retains more window detail than the phone framing.
- Checked all clean plates, foreground crops, contact sheet, alpha bounds and handoff points. Corrected close-up framing and added a proper overhead nozzle. Seat and hand fit are layout estimates until character assets exist.
- [12 licensed effects](effects.md), 11 used. Auditioned the mix and revised the fork and card contacts. [Credits and usage](licenses.md). Stereo 48 kHz PCM 480,000 frames per stem, 10.000 seconds. Measured −13.7 LUFS and −2.1 dBTP WAV, −13.6 LUFS and −2.0 dBTP decoded 192 kbps AAC. No clipping. Checked PCM silence sample by sample.
- [Player evidence and prompts](characters.md) complete. Relevant supplied Wirtz and Gakpo material still required. No likeness drawings, acting keys or contact tests yet. No inspected animation score. Written 45/50 preserved. Pilot feasibility 3/5 given delivered set and sound, with actor dependencies outstanding.
- Stop at this package. After explicit resumption and eligible references, match December details, draw the seated keys and hands, stage the provisional lettering and test contacts against audio. Verify real movement and overlap before any readiness assertion. No full-episode clearance implied.