---
name: shorts-production-tracker
description: Track each FootballShortsStudio Short from story choice through final render. Use when starting, continuing, checking, correcting or handing off any episode or asking what comes next.
---

# Shorts production tracker

Read [studio rules](../../../AGENTS.md), [state](../../../docs/PRODUCTION_STATE.md) and [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md). Use the existing specialist for each step. Keep one episode per ledger. Report the current step, inspected evidence, blockers and next action. Stop after the requested step unless explicitly asked to continue across steps.

Read [the creator's standing workflow](../../../docs/SHORTS_WORKFLOW.md) on every new Short and resume. Handle routine fixes within each stage. Submit the inspected result and wait for the user's approval before advancing. Record the actual scope of the reply. Story selection starts planning. It does not approve unseen work. Once the user approves the submitted version, finish the internal checks and prepare the next stage without asking twice.

## Seven steps and completion evidence

1. **Choose the story and plan it.** Use football-story-generator with live news, interest, exclusions, originality, personality and meme checks. Rank five, recommend one and stop. Save batch ID and pending choice in production state. Only after explicit choice, record selection and finish selected creative review, screenplay, storyboard, timed scene plan, shot contracts and acting beats. Log written score /50 and separate feasibility /5. Attach selection, review and plans. No artwork yet.
2. **Collect visual assets.** Apply the [background and prop method](../../../style-bibles/CREATIVE_DIRECTION_V3.md#backgrounds-and-props) before reuse or creation. Attach the R01–R14 visual review and phone-size preview to Step 2. Start story-asset-collector in stages. Inventory all dependencies by scene. Inspect cleared backgrounds, depth layers, masks, props, interaction states, fonts and rights. Attach the visual inventory and actual files. List outstanding sound and cast needs for steps 3 and 4. Defer full readiness until those are resolved.
3. **Prepare sound.** Use football-sound-finder and the [14 listening studies](../../../research/reference-intelligence/sound-design/MEMORY.md) first. Map sound and deliberate quiet to frames, audition cues, verify use-specific rights and prepare stems. Attach cue sheet, rights records and selected files. Reserve final sync for the edit.
4. **Build characters and emotion charts.** Use football-character-generator with permanent library reuse, targeted research, cast notebook, individuality and supplied-source checks. For each character save a labelled visual chart and frame map with permanent ID, period, scene, trigger, intention, gaze, brows, mouth, pose, hands, transition, hold, recovery and asset link. Inspect the hardest reaction and contact in isolation. Attach charts, approved assets, test review and a fresh passing live asset manifest.
5. **Assemble and edit.** Recheck live readiness before animation. Stage characters against the cleared layers. Check perspective, feet, shadows, eyelines, occlusion, contact and camera continuity. Follow the reference review below. Sync and mix to the final action frames. Attach edit decisions, timeline, mix and clean local 720×1280 draft with Phase B evidence.
6. **Review and repair.** Follow [Phase C](../../../docs/PHASE_C.md) and [Phase E](../../../style-bibles/PHASE_E.md). Inspect at phone size, muted, sound alone and together. Check hook, acting, readability, cuts, payoff, audio, rights and technical output. Record inspected V3 /100, feasibility separately, specific fixes and retests. Attach review and controller draft PASS for the current cut. Stop on unresolved blockers.
7. **Render and verify.** Recheck the draft decision. Render locally at 1080×1920, 30 fps, H.264 yuv420p, AAC, faststart. Inspect the master and FFprobe results, verify cover, metadata and licences, rerun the controller on the final package and record versioned learning. Attach master, review and final PASS. Never upload.

## Reference review for every edit

Use football-reference-intelligence with the [14 recordings](../../../research/reference-intelligence/inventory.md), [story studies](../../../research/reference-intelligence/storytelling/STORIES.md) and listening studies. Keep a short R01–R14 comparison in the edit notes with observation, applicable beat or reason to skip, and resulting decision. For each important cut record scene, frame, what changes, who notices, reaction delay, hold, camera distance and sound or silence. Compare alternative timings on the draft. Verify the reveal reads on mute and the sound supports it. Carry forward techniques only. Never import recordings, copy sequences or impose a single timing on every story.

## Record and resume

Run from project root with .venv/Scripts/python.exe scripts/shorts_tracker.py SLUG after selection. No arguments lists the steps. Use the existing selected episode folder. Append one of these forms to the command, replacing placeholders.

    --block N --note "What failed and what to fix"
    --submit N --note "Review summary and scope" --files PREVIEW
    --approve N --note "Actual user decision and scope"
    --complete N --note "What was inspected and the outcome" --files PATH1 PATH2

Use --submit before review, --approve only following explicit user direction and --complete after the required checks. Resubmit replacements. Use project-relative paths to actual evidence, including stable stage snapshots for evolving inventories. The script checks order and file integrity only. Inspect contents and run specialist checks before recording completion. Never use a ledger entry as creative approval, rights clearance or controller PASS. Reopen a prior step with --block and recheck dependent work after changes. Keep earlier versions. Update production state with episode, step, result and next action. Preserve unrelated pauses and archives.
