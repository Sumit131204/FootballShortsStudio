# FootyToons · direct comparison
25 December 2026 · inspection of existing work only

The owner reports publication of The Never-Ending Race. The upload-to-file match remains unresolved. [Preview v4](../exports/ronaldo_pele_preview_v4.mp4) and [local final](../exports/final/ronaldo_pele_never_ending_race_FINAL.mp4) both have 1,200 frames at 30 fps. Their sampled staging, major audio onsets and quiet spans match. They are separate files. This review makes no claim about YouTube processing or performance.

## Read the sheets
[Large staging comparison](../references/images/v3/compare.jpg) · [face crops](../references/images/v3/faces.jpg) · [motion and holds](../references/images/v3/movement.jpg) · [sound envelopes](../references/images/v3/audio.jpg) · [measurements](../references/images/v3/metrics.txt)

![Comparison overview](../references/images/v3/overview.jpg)

Rows run A/B/C (captures 101603, 102033, 102248), V/F (v4 and final), E (Bruno expression test v2), D (animation test v1), X (Bruno direction v3, an older test unrelated to this standard), T (After You archived test footage inspected only). Face crops read across in the same order. Staging samples use seconds, motion uses frame numbers at nine-frame intervals. Audio rows have independent durations. Tests are craft evidence, not full stories. No earlier production resumed.

## Assessment
**The race reads as illustrated score updates.** There is a clear rivalry and an excellent exhausted silhouette. Too often the phone explains a new score, one player demonstrates a familiar kick and the edit supplies the next conclusion. The most important missing drawing is often the one between seeing evidence and deciding what to do about it.

|Dimension|Observed contrast|Change to make|
|---|---|---|
|Identity and proportion|A 3 s gives four different necks, shoulders and mouth projections in one read. B 10 s contrasts a small seated torso and huge soles with a blocky witness. C 9 s makes chest width a threat. V/F 6–18 differentiate hair and kits better than habitual movement. T pairs similar small bodies with detailed faces.|Compare the cast at equal apparent height, then hide heads and numbers. Design weight and posture separately.|
|Face|V/F 5 has a strong brow and unequal projected eyes already. But the repeating curl pattern, gradients and evenly finished lines compete with the pupils. E/X show pores, separated teeth and hair strands over much simpler bodies. A and B use single dark jaw shapes, interrupted teeth and asymmetric lids. C stretches chin and neck together.|Keep recognizable contours and spend detail at the point of thought. Reduce microtexture, never homogenize asymmetry.|
|Emotion|V/F 27 and 37 have readable fatigue and stare. At 19–22 the body snaps from kick to fatigue with little visible conflict. E/X's gift is often suspended beside the body. B holds paper between reader and giver. A shows different ways to resist a shared result.|Tie observation to a stopped task and make one hand or shoulder retain the old intention.|
|Movement|V/F 19–22 average 23 substantial changes/s, E 29.3, D 29.3, X 24.7, T 30. A 11.3, B 3.3 and C 11 in the sampled windows. D 4–5.4 rotates a nearly rigid figure through a fall. T returns to familiar broad poses. C changes leg shape under a stable grip.|Stop interpolating through every thought. Check load, passing shape and contact separately. Higher difference rates do not establish better animation.|
|World|V/F trophy shelves, cloud texture and pitch stripes are competently lit but all compete at similar contrast. A clocks and furniture mark time. B backgrounds blur just as the ticket must be read. C silhouettes against the sky.|Allocate contrast by beat and give one set element a consequence.|
|Writing|V/F phone near 3, 11 and 36 explains the rivalry. Spoken and written lines at 28–32 explain the retirement joke. A changes the means of escape. B adds a second reading through fan culture. C changes scale before showing numbers.|Mute and obscure dialogue captions. Check that each new attempt changes the relationship or stakes.|
|Camera|V/F moves among isolated inserts, pitch and cloud views. Pelé and Ronaldo rarely occupy a common physical problem. X uses a cut to magnify surprise. A uses the sill to reveal the result, B scans rank, C changes camera distance for power.|Design the shared axis and gaze destination before cutting. Preserve a wider witness if the relationship carries the gag.|
|Sound|V4 has a fanfare, celebration, chime, kick accents, breath and dialogue. Quiet below −50 dBFS at 11.65–15.10 and 36.15–38.8 leaves some gestures unsupported. D has no comparable sustained quiet. A's 45–47.7 gap asks whether the TV survived. B withdraws the beat while the ticket is read. C changes register and density with scale.|Keep silence where the audience has a prediction. Rehearse the cause, anticipation and answer as one audible phrase.|

## Inspected editorial diagnostic
One score for the shared local cut. No inferred metrics or scores for isolated tests. The score is an editorial judgment independent of release QA.

|Category|Points|Reason|
|---|---:|---|
|Concept|12/20|A posthumous rivalry is easy to grasp but repeated phone updates do most of the work.|
|Hook|8/15|The cup is readable at zero. A dense milestone panel competes with the first action.|
|Impact|8/15|The exhausted player and calm opponent contrast well. The central joke needs explanatory speech.|
|Identity|9/15|Recognizable, especially in close view. Less distinctive motion and stance.|
|Animation|6/15|Readable key silhouettes. Repeated hard changes between line of action and fatigue.|
|Cinema|5/10|Useful inserts, limited shared geography and recurrent resets.|
|World|3/5|Clear heaven and earth contrast, competing textures.|
|Sound|3/5|Distinct effects and breathing, uneven support between them.|
|Total|54/100|Independent feasibility 4/5 for reproducing this level locally, supported by both existing files. New V3 craft remains unproven.|

## Pipeline diagnosis
The existing engine already supports joints, changing anchors, full-head swaps, ownership, depth and sample-based audio. The historical result does not prove a library limitation. A planar transform keeps the same interior drawing when a jaw, loaded foot or foreshortened elbow should change. A timestamped swap cannot infer why it occurs. A grip pivot alone cannot draw fingers around the near side. A smooth camera curve can conceal weak posing. Some assets simply lack the intervening silhouette. V3 checks the clocks and evidence, while artwork, masking, informed timing and actual viewing remain necessary. See [implementation](PHASE1_V3.md).
