# Production improvement log and version history

Append after every pilot and completed Short. Include version, date, user feedback or pending status, timecodes, what worked, cause, owner, classification, correction, tests, observed results and remaining limits. Keep experiments local until evidence supports adoption. Preserve prior receipts. See [acting standard](../style-bibles/PHASE_E.md).

## 1.0 | 24 December 2026 | Never Pass Him the Bill

[Comparison and visual evidence](../episodes/never-pass-him-the-bill/phase_e/README.md) · [V1 record](../episodes/never-pass-him-the-bill/phase_d/README.md) · [Baseline](../backups/phase-e/never_pass_him_the_bill_pilot_v1.mp4) · [Pre-edit backup](../backups/phase-e/pre-update.zip)

**V1 feedback** The user approved the artistic foundation and requested stronger physical contact, natural emotional progression, mobile framing and comic pauses. Keep organic silhouettes, illustrated café, role captions, paired pass and payment motif, chirp and quiet. Avoid changing approved designs.

|Class|Evidence and cause|Change and owner|Validation and limitation|
|---|---|---|---|
|Episode-specific correction|0.80 mismatched pin and carry. 1.63 abrupt eating pose swap. 6.00 card jumps.|Phase E pilot.py keeps grip and stack together, cuts to the bite and carries the hand with the card.|Compare F17–31, 45–56 and 166–180. Forkful scale and offscreen swallow remain editorial shortcuts.|
|Episode-specific correction|8.47, 8.63, 8.80 competing reaction keys erase Wirtz's intent. 9.43 card salute weakens Gakpo's accusation.|Keep plot from 243 to 299. Side stare starts at 225. Remove salute.|Final sequence sheets show the same two drawings at the return. No viewer response yet.|
|Permanent studio standard|Unrelated drawings and simultaneous changes arose from choosing available poses without recording the thought.|Board motive and hold in acting_beats. Check timing, conflicts, duplicated layers, idle, audio and camera-space contact. Keep a human visual review.|38 tests pass including eight new Phase E cases. Cue offsets compare frame metadata. The checks cannot certify humor, identity, weight or grip.|
|Experimental creative preference|The first wide shot buried the bite. The ending competed with a toast.|Try close reverse angles at 1.50 and 1.87 and a quiet paired hold from 9.13.|Reviewed miniature sequences. No universal cut length or compulsory silence.|
|Permanent studio standard|A generic joke can survive a cast swap.|Editorial intake asks for football-specific causality, a verified event and fictional escalation before ranking five.|Existing isolated editorial tests passed. No live batch created.|

**V2 feedback** Pending. All 300 frames compared. Final and locked draft share identical AAC. Pilot only, no continuous synchronized inspection or release approval. Remaining limitations and timestamps are in the comparison.

### Files changed

- Studio scripts updated in scripts/direction.py and scripts/quality.py. Added scripts/test_phase_e.py. Acting review is required for new episode QA. Older animation plans need acting_beats before renewed episode QA. Historical receipts stay intact.
- Phase E local scripts in episodes/never-pass-him-the-bill/phase_e include pilot.py, inspect_pilot.py, motioncheck.py and review_pilot.py adapted from the frozen Phase D files, plus compare.py and acting.json.
- Standards and handoff in AGENTS.md, style-bibles/PHASE_E.md, CREATIVE_DIRECTION_V2.md, FACIAL_EXPRESSION_GUIDE.md, ANIMATION_STYLE_GUIDE.md, templates/stories/acting.json, creative.md, editorial.md, docs/PHASE_C.md, AGENT_HANDOFF.md, PRODUCTION_STATE.md and this log.
- Direct SKILL.md edits pending. Automatic approval review blocked the persistent shared changes. No skill file was modified. Proposed scope covers football-character-generator, football-character-designer, character-consistency-manager, character-rigging-engineer, football-animation-director, storyboard-director, wf-storyboard-generation, football-story-generator, viral-opportunity-strategist, audience-retention-analyst, football-audio-designer, short-form-video-editor, video-quality-reviewer, wf-quality-review and video-rendering-engineer.

## 24 December 2026 · The Never-Ending Race · Phase A recovery and static review

Observed gap — story and retention review, two sound inventories and references were present. All eleven requested production documents and the current episode handoff were absent. Both resume documents pointed to the earlier café pilot. No terminal failure log explains why the prior run stopped. The demonstrable workflow cause was the absence of an enforced complete input check. The collector required numbered selection and checked some inputs only after that lookup. A directly selected story could reach handoff without equivalent evidence.

Correction — production.py --check-phase A or B verifies inputs independently of rendering. Live collector CLI checks A and production CLI checks B. The two relevant skills now require the check, evidence-based recovery and a rerun. A checks clocks, cast, asset inventory, cues and structured handoff. B also checks candidates, hashes and previews. Direct selection still has no numbered receipt. No selection or live collector bypass. Backups under backups/race-phase-b. The new mandatory format means older episodes need their metadata migrated before live CLI use.

Regression — scripts/test_story_assets.py exercises a temporary copy with each mandatory input missing, blank and each JSON malformed, plus timing, acting, prop, audio, documented absence and owner mutations. Three collector and six production tests passed. Static contact review found visible padding around the reusable football. Compare actual alpha edges at the kick instead of aligning the file rectangle. At 38.8 seconds the pickup grin was replaced by tired resolve. No motion claims or new scoring rules.
## 24 December 2026 | The Never-Ending Race · opening pilot and private preview development

User requested the existing cast and supplied eleven original source sheets. [Opening](../episodes/ronaldo-pele-never-ending-race/phase_c/pilot_grid.jpg) · [Contact review](../episodes/ronaldo-pele-never-ending-race/phase_c/corrections.jpg) · [Second pass](../episodes/ronaldo-pele-never-ending-race/phase_c/v2_test.jpg). Owner is the single studio agent. Feedback pending.

|Evidence and cause|Episode correction|Reusable change and regression|
|---|---|---|
|Phase B confirmed file presence without distinguishing an uploaded source from studio candidates. The collector only understood numbered selections.|Matched the actual uploaded sheets to the provenance of all character cutouts. Retained candidate status outside the private review.|scripts/phase_b_sources.py plus scripts/production.py package art and check supplied source hashes. scripts/story_assets.py and scripts/direct_preview.py verify the private direct-selection case. docs/PHASE_B.md records scope. Rechecked 85 archived files and both named roles. The direct collector currently targets the 1,200-frame case.|
|A 43.3 MiB contact proof exceeded HyperFrames’ 16 MiB single-page limit because sprite data repeated.|Moved repeated artwork into project media with hash-based filenames.|scripts/production.py externalizes raster data above 4 MiB. The 55-image sample compiled at 230 kB and rendered. Three collector tests and six production tests passed.|
|0.0–4.1 s. Label obscured score and a boot crossed the bench. 25.4 s. Painted glove duplicated released pair.|Adjusted caption, bench depth and release mask. Kept both trophy grips painted into the pose.|phase_c/picture.py. Rechecked score and bench on the contact proof and counted gloves through F746–765. Art-specific fix only.|
|6.3–34.4 s. A nominally aligned kick had 130 ms of lead-in. First harp source was nearly silent.|Trimmed each impact, rejected weak source and measured attacks before mixing. Shifted two landings with the revised dive.|phase_c/mix.py rejects near-silent takes and checks attack latency. Selected transients within 14.85 ms. No global mixing preset.|
|6–10 and 18–20 s. First cut left a diving pose above the surface. 12.6 s. Portrait was opposite the player's eyeline.|Added landing and settle keys, moved portrait left and adjusted palm, chin, ankle and leg rotations.|phase_c/picture.py. Check trajectory and facing on both sides of a cut. Limited hand-drawn states still constrain detail.|

No skills changed. Episode scripts stage.py, picture.py, mix.py, preview.py and check.py live under phase_c. No change to approved artwork or source audio.

## 24 December 2026 | The Never-Ending Race V3 · supplied audio

The earlier workflow treated missing independent evidence as a blanket hold. After explicit episode authorization, replaced the indistinct shout at 1.8 s, ducked brass and crowd, remixed 61 events and used 18 supplied recordings. See [V3 review](../episodes/ronaldo-pele-never-ending-race/qa_report.md). Updated football-audio-designer and copyright-and-licence-reviewer skills, scripts/audio_rights.py and scripts/direct_preview.py. Episode mixer is phase_c/mix_v3.py. Approval is keyed to episode, evidence and file hash. Same-episode approval passed. Different episode, changed hash, absent evidence, unknown status, restricted status and conflicting rights were rejected. V3 video stream hash matches V2. No change to picture. Feedback pending.
## 24 December 2026 | Phase C.1 · The Never-Ending Race V4

The user approved the V3 visual foundation and asked for stronger acting. Private preview only. [Defects before edits](../episodes/ronaldo-pele-never-ending-race/phase_c/v3/defects.md) · [Pilot](../episodes/ronaldo-pele-never-ending-race/phase_c/v4/pilot_grid.jpg) · [Corrected keys](../episodes/ronaldo-pele-never-ending-race/phase_c/v4/corrected_samples.jpg) · [Regression](../episodes/ronaldo-pele-never-ending-race/phase_c/v4/regression.txt) · [Architecture](../episodes/ronaldo-pele-never-ending-race/phase_c/v4/architecture.txt).

|Problem and cause|Episode action|Permanent change|Evidence and limit|
|---|---|---|---|
|0–3 s. Missing premise, expression seven frames behind audio. Old board carried a ratio only.|Dated, attributed figures. Airborne open mouth at F54. Cup rattle tied to F64 compression.|football-story-generator, audience-retention-analyst and football-audio-designer connect the first meaningful action to the payoff, question the opening and mark audible attacks.|Compare F17 and F54. Trophy counts vary by source. Approved V3 audio preserved, deeper duck.|
|3–6 and 36.5–38.8. Full poses had different centres. Whole-figure movement could obscure intent.|Longer bench contact, one up-look and aligned final release. No idle during payoff.|football-character-generator and football-animation-director use 40 reaction choices in style-bibles/PHASE_E.md. templates/stories/acting.json carries a refinement section.|scripts/direction.py audit_refinement flags missing triggers, hold changes and unsupported rapid changes for review. No new head drawings.|
|16–26. Repeated wide framing and motion of a planted shoe. Glove layered over a painted glove in the first proof.|Low strike insert, closer recovery, keeper detail, hand depth switch and planted run and exit intervals.|storyboard-director, character-rigging-engineer and video-quality-reviewer add purpose, release and adjacent frame checks. Added pose-specific rig records for all three local candidate folders.|Seventeen geometric tests including two sole intervals. These measure selected anchors only. First test fixture lacked a character and was fixed. Three missing rig records were derived from actual plans.|
|32.5 s. Ball moved without support before the boot arrived.|Support on cloud wisp. Ball remains stationary until F984.|scripts/direction.py distinguishes passes from stationary strikes and checks cue timing and missing art. scripts/test_refinement.py covers invalid and valid inputs.|47 tests passed including eight new ones. Architecture verified 30 specialist skills, 12 workflows and 420 links. Contact masks still require inspection.|

Episode scripts are phase_c/refine.py, mix_v4.py, preview_v4.py and compare_v4.py. The reusable validator is opt-in for plans with refinement data. No automatic aesthetic pass. Eight existing skills updated. No new skills. Backups under backups/race-v4. Keep the existing phase_c/check.py measurement workflow. Owner is the single studio agent. V4 feedback pending.

## 24 December 2026 · The Never-Ending Race · D1

User approved V4 for rendering. Publication pending. Rendering and QA retained the 3 s interruption, 18.93 s sip and 36.5 s silence. Local delivery check paired identical source hashes with a 1,200-frame grayscale comparison and decoded PCM equality. No timing correction needed. One unidentified nonblocking 404, all media accounted for. The close-up softness comes from finite source resolution. Direct selection does not supply the numbered release receipt. Keep its separate record. No global rule change. 47 tests and architecture passed. 82/100, 3/5 feasibility. No audience data. [Review](../episodes/ronaldo-pele-never-ending-race/phase_d/QA.md).

## Both Feet on the Floor | Private cut 2 | 25 December 2026

Use the [checked draft](../episodes/both-feet-on-the-floor/renders/direction/draft-checked.mp4) and [review](../episodes/both-feet-on-the-floor/qa_report.md). These supersede previous cuts. The user preferred more energetic cartoon reactions. The editor separated the foot shadows at 15.67 s, closed the ankle seam at 0.4 s and moved the finger off the shorts at 5.33 s. Audio added the idea bell, sock accent and one cricket. Verified all 780 frames by decode and inspected contact triplets. Creative 88/100, feasibility 3/5. Step 6 blocked pending a native Phase B receipt. Private scope only. No final export. Preserve independent pauses.

For future Shorts consult [sound preferences](../research/reference-intelligence/sound-design/PREFERENCES.md) and the [local soundboard](../assets/sound-effects/cartoon-reactions/index.html). Use specific reactions and short score changes only where motivated by the action.


## Both Feet on the Floor | Private Full HD screening v1

[1080p video](../episodes/both-feet-on-the-floor/renders/private-v1/Both-Feet-on-the-Floor-1080p.mp4) and [technical evidence](../episodes/both-feet-on-the-floor/renders/private-v1/hd-qa/verification.json). The local Pillow and FFmpeg renderer reproduced the checked 720p file byte for byte before compositing the original layers at 1080x1920. Checked all 780 frames against the smaller cut at thumbnail scale and inspected the largest difference at frame 250. Same shot and expression. AAC packets match. Both streams measure 26 seconds. Private viewing only. Public release remains blocked at step 6 pending the native pipeline and applicable rights. No upload.


## United Christmas Hotel | Private 1440p v1 | 25 December 2026

[Seven-stage process](../episodes/united-christmas-hotel-2026/process-history.md) · [53-second source](../episodes/united-christmas-hotel-2026/renders/direction/hotel-jerseys.mp4) · [Private verification](../episodes/united-christmas-hotel-2026/renders/private-2k/verification.json)

The creator flagged missing legs, an oversized blanket and rushed storytelling. Character design extended the poses and attached shirt badges. Editing preserved witnesses and gave the reveals more time, from 38 to 50 seconds. Audio and animation added three seconds for the supplied laugh and shout. At F1547 only the lips pop. Check the enlarged jawline seam in future tests. The episode-specific 2K request and recording permissions stay local.

Private preflight scored 87/100 with feasibility 4/5. All 1,590 frames compared and the AAC payload matched the source. No verified audience data. The native release receipt remains unavailable. The 2K file was absent at the later memory check. Save a source record alongside every private delivery and verify the path when resuming.
