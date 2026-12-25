# FootyToons · Phase 1 reference learning
25 December 2026 · local research and workflow changes only

**14 discovered, 14 distinct by SHA-256, 14 successfully measured and interpreted, 14 visually inspected, 14 listened to through the end.** No pending recordings. No excluded recording used. This is persistent evidence retrieval. No model was trained.

[Inventory and individual reports](inventory.md) · [Reference register](registry.json) · [Resume state](PROGRESS.json) · [Craft findings](CRAFT.md) · [Studio comparison](../../docs/CREATIVE_GAP_ANALYSIS.md) · [Creative Direction V3](../../style-bibles/CREATIVE_DIRECTION_V3.md)

## Most useful change

Decide who notices last. In R10 the screen changes at 2.07 s. Several teammates are distressed by 4.17. Mbappé still looks forward at 5.83 and throws his head back at 5.87. One wrist carries the previous intention through the change. R14 instead turns two rivals to a new target together at 21.37. Synchrony makes the alliance visible. Neither timing should become a fixed studio rule.

## Find the evidence

|Question|Evidence and use|
|---|---|
|How far can anatomy vary?|[Measured grid](facial-anatomy/measure.jpg), [plate 1](facial-anatomy/plate1.jpg), [plate 2](facial-anatomy/plate2.jpg), [22 profiles](characters/profiles.json). Compare projected proportions, jaw construction and support before choosing a view.|
|What changes first?|[Reaction strips 1](facial-anatomy/reactions1.jpg), [reaction strips 2](facial-anatomy/reactions2.jpg), [31 contextual states](expressions/library.json). States are rehearsal proposals. Mode values index the zero-based timing options, whose units are 30 fps frames.|
|How does each joke develop?|[Beat profiles](comedy-timing/profiles.json), [functional windows](comedy-timing/windows.json), [supported ranges](comedy-timing/ranges.json), [recurrence](storytelling/patterns.json), [conflicting readings](conflicts.json). Missing windows remain unknown.|
|Which part happened?|[New incident records](../football-memes/reference-cases.json), [earlier sources](../football-memes/evidence.json), [gestures](../football-memes/gestures.json), [supporter samples](football-memes/supporters.json). Read source and context separately. The 26 records include club and roster links, not 26 proven meme origins.|
|What should be heard?|[Full cue index](sound-design/cues.json), [requirements](sound-design/requirements.json), [local candidate check](sound-design/local-check.json). Name matching found candidates for steps, movement, impact and spectators. Glass, commentary, crying, laughter, night ambience and music need manual search or clearance if needed. No file is approved by a name match.|
|How does our work compare?|[Existing work](studio.jpg), [larger timestamped comparisons](../../references/images/v3/compare.jpg), [review checks](quality-benchmarks/checks.json). Keep /50 written, /100 inspected and /5 feasibility separate under the existing V3 scoring standard. No new production score.|

## Method and limits

FFprobe supplied stream metadata. FFmpeg supplied mono 16 kHz audio for 50 ms RMS, dominant bin, positive spectral flux and autocorrelation. P10 and P95 describe the distribution of window levels. These are neither integrated LUFS nor a music identification. Pulse estimates are exploratory. Listening used separate full-length mono decodes. Cue labels and apparent synchronization are interpretive, with possible tens of milliseconds of decoder offset. No reference audio was stored for production.

OpenCV decoded every frame. The picture bounds are a thresholded union of sampled frames at 144 × 256. Analysis excludes edge strips. The human read ignores watermarks, pointer and player controls. Some remain visible on evidence sheets and may affect numbers. Motion logs report grayscale mean difference, proportion changing by more than 20 levels and strongest local block. Update counts use over 1% changed area. This measures visible change including camera and compression, never authored drawing FPS. Cuts are candidates. The hand-reviewed beats include meaningful reframes, actions and reveals. Peak-selected strips combine local changes and nearby sound onsets. Additional manually located native-source crops refine short changes. No claim of viewing every individual frame by eye.

R11 returns to its opening at 29.83 s and R12 at about 22.37 s. Ignore those tails. The opening control overlays and short freezes cannot establish an accidental pause. No confirmed cross-file duplicate. The overlap screen compares runs of eight or more perceptually similar sampled frames with several distinct hashes. Repeated backgrounds can trigger false positives. Crops, speed changes, different rates or short inserts can defeat it. Only byte-identical material skips independent review. Timing calculations describe selected spans within these recordings. Group labels are editorial judgments. See each overview for changes of camera within a single composition.

Fan samples are individual comments or threads. Dates marked inferred need checking before quotation or factual use. A roster hit cannot establish a gesture, rivalry, private feeling or endorsement. Some cameo identities, the precise R10 match and the motives behind R09 remain unresolved. No verified impression counts or claims about fan consensus. Dynamic search is agent-led. Check dated primary evidence, alternate readings and current roles whenever an angle changes. Where a profile lacks documented celebrations or interviews, leave those fields unknown and research before use. No portrait, music or source license is implied.

## Operation and verification

Run the following from the studio root with FFmpeg and FFprobe available. The index is on demand. It hashes each eligible file, keeps stable content IDs, caches metrics and comparisons, and rebuilds derived summaries. Changed files receive a new ID. Old case folders remain available. Never edit metrics to transfer approval.

```powershell
.venv/Scripts/python.exe scripts/reference_index.py
.venv/Scripts/python.exe scripts/reference_guide.py character "Lionel Messi"
.venv/Scripts/python.exe scripts/reference_guide.py select "evidence connects" "score"
.venv/Scripts/python.exe scripts/reference_guide.py board ref-turnaround
.venv/Scripts/python.exe scripts/reference_guide.py motion R10
.venv/Scripts/python.exe scripts/reference_guide.py sound
.venv/Scripts/python.exe scripts/reference_guide.py quality
.venv/Scripts/python.exe scripts/validate_studio_architecture.py
.venv/Scripts/python.exe -m unittest discover -s scripts
```

For new material follow [football-reference-intelligence](../../.agents/skills/football-reference-intelligence/SKILL.md). Check alias and overlap flags before appending a hash-bound entry to [studies](studies.json). Update windows, profiles, conflicts and fan evidence where warranted. Run scripts/reference_publish.py. The fixed crop helpers are for these 14 sources. Select new coordinates when adding others. For character work use [football-character-personality](../../.agents/skills/football-character-personality/SKILL.md). Separate interview evidence, gestures, identifiers and fictional behavior. Require supplied material for public-figure animation.

[Full per-file audit](audit.md) lists changed, added and retained skills, workflows, templates, scripts and guides. Signal lines are search hits, including prohibitions and historical examples. Two skills were added and 28 updated. New scripts are reference_index.py, reference_publish.py, reference_faces.py, reference_closeups.py, reference_guide.py and test_reference_intelligence.py. Updated scripts are audit_v3.py, character_library.py, creative.py, direction.py, football_memes.py, performance_v3.py, quality.py, reference_v3.py, story_assets.py, story_batch.py, test_creative.py and validate_studio_architecture.py. The legacy sheet path now selects A/B/C by exact name. The earlier [migration](../../docs/PHASE1_V3.md) retired mandatory Bruno likeness, fixed proportions, continuous idle, routine zoom, and prescribed score or silence. This pass also removed compulsory opening motion and the seven-day starting window. Historical examples remain nonbinding.

Batch creation retrieves devices and fan readings. New batches require distinct mechanism descriptions, with human review for semantic similarity. The selected worksheet loads comparable timing. Character requirements retrieve anatomy and dated sources. Native direction returns study guidance. Dry schedules accept contact_locks with joint, start, exclusive end, pixels and either point or other joint. The collector writes sound_requirements.json and excludes study evidence. V3 episode review requires timestamped PASS or FAIL evidence across 13 checks. A missing observation cannot pass. Human inspection still determines which eye is aimed correctly, whether a joke works and whether music fits.

[Regression log](validation.log) · [Architecture verification](architecture.log). Tests include duplicate, rename, replacement, exclusion, overlap, story diversity, worksheet timing, character lookup, motivation, drift, sound and review. No live episode, production render or channel operation was used. The on-disk changes do not establish the quality of a future render.

Recovery archives are backups/intelligence-before.tar (SHA-256 705C4AEC83AD7BC6B1EBB3F97240D7EBCC6B673C999A9EA6639E2ADF00191C29) and backups/intelligence-docs-before.tar for the two catalog documents. Extract to an empty review directory and compare with the audit before restoring any existing file. New paths are separate. Do not overwrite publication data.

## Stop here

The next separately authorized test should show a readable change of intention at phone size, one anchored hand retaining its task as the neck changes shape, a second observer with a distinct response and a deliberate hold. Check silent, sound-only and combined reads, adjacent contact frames and identity consistency. Require the still brief or shot contract and appropriate sources first. After You remains paused. Christmas remains archived.
 
[Study rights and tool manifest](license-manifest.json) covers the source hashes and comparison sheets. No rights transfer to production.
