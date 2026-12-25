# Public-Figure Reference Request — After You (`after-you-001`)

To animate recognizable caricatures of **Danny Welbeck** (Chelsea `#18`) and **João Pedro** (Chelsea `#9`) in the approved Bruno Fernandes illustration style without violating `AGENTS.md` / public-figure animation gates or substituting generic cartoons, please supply authorized reference photographs for both players.

## Exact Photos Needed

### 1. Danny Welbeck (`danny_welbeck_source`)
Drop clear, unedited, unobstructed photos into:
- Primary drop path (required by collector): `assets/characters/incoming/danny_welbeck_reference.png` (or `.jpg`, rename/confirm)
- Helpful extra angles (optional, improves consistency across shots):
  - Clear **front-facing portrait** (neutral or slight smile, current low-fade buzz cut & neat short beard/mustache)
  - **Three-quarter angle** (looking slightly right, matching screen-left placement in `S01`, `S03`, `S04`, `S06`)
  - **Natural surprised / smiling reaction** (helps calibrate brows, eyes, teeth)

### 2. João Pedro (`joao_pedro_source`)
Drop clear, unedited, unobstructed photos into:
- Primary drop path (required by collector): `assets/characters/incoming/joao_pedro_reference.png` (or `.jpg`, rename/confirm)
- Helpful extra angles (optional, improves consistency across shots):
  - Clear **front-facing portrait** (neutral or slight smile, current short-medium dark hair faded sides & light chin-strap/stubble)
  - **Three-quarter angle** (looking slightly left, matching screen-right placement in `S01`, `S03`, `S04`, `S06`)
  - **Natural surprised / smiling reaction**

## What to Avoid
- No AI-generated images, caricatures, heavily edited filters, sunglasses, hats, or obstructed faces.
- Please confirm you have permission/authorization to supply the reference photos for our caricature animation workflow.

## Style Reference (Already Present)
- Illustration style master B: `assets/characters/bruno_fernandes/master/front.png` (used strictly for line weight, warm two-tone shading, ~36% oversized head proportions, and compact athletic body — **never** for Danny's or João's facial identity).

## What Happens Immediately After You Supply Both
1. Register supplied sources in `collection.json` (`user_supplied: true`).
2. Generate `danny_welbeck` & `joao_pedro` masters + only the story-required expressions/poses (`28` targeted states total, batched cleanly onto aligned sprite sheets to save credits).
3. Run `character_library.py align` and `register`, visually verify likeness & sheet contacts.
4. Re-run `scripts/story_assets.py after-you-001` until `ready: true` (`exit 0`).
5. Assemble `animation_plan.json` and render the complete `540×960` `30 FPS` H.264/AAC HyperFrames preview (`episodes/after-you-001/renders/direction/draft.mp4`).
6. Run Phase C QA review (`scripts/quality.py draft`) and present the preview for your personal approval before any `1080×1920` final render.
