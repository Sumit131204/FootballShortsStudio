---
name: character-consistency-manager
description: >-
  Maintains strict visual consistency across episodes by tracking character
  identity files, colors, proportions, outfits, and accessories, preventing
  unnecessary asset regeneration and flagging off-model generations.
---

# Character Consistency Manager

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets. Run [football-meme-intelligence](../football-meme-intelligence/SKILL.md) before screenplay and on cast changes. Carry the evidence decision into silhouette and acting. Use [acting](../../../style-bibles/CHARACTER_ACTING_V3.md) and [timing](../../../style-bibles/ANIMATION_DIRECTION_V3.md). Compile performance_v3.py for staged reactions before handoff.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Enforce [CHARACTER_DESIGN_V3.md](../../../style-bibles/CHARACTER_DESIGN_V3.md) and [STYLE_CONFIG.json](../../../style-bibles/STYLE_CONFIG.json).


## V3 character construction
Inspect [V3 evidence](../../../style-bibles/REFERENCE_ANALYSIS_V3.md) for technique. Choose actor-specific silhouette, ink, gaze, pivots and contact. Preserve approved same-period continuity only.

## Activation Conditions
- Before creating any character asset or starting a new episode storyboard.
- Whenever a newly generated character image, expression, or frame must be checked against approved character identity specs.

## Required Inputs
- Character ID(s) in `assets/characters/<char-id>/identity.json`
- Candidate asset or episode frame to verify

## Expected Outputs
- Consistency audit verdict (`PASS` / `FAIL` with specific color/proportion mismatches) or updated character identity manifest.

## Character pipeline

Use football-character-generator lookup before research. Verify master hashes, era, anchors and quality, then register real files through scripts/character_library.py.

## Execution Procedure
1. Read `assets/characters/<char-id>/identity.json` (hex palette, approved silhouette and contour, outfit/accessory lock list).
2. Inventory existing poses, expressions, and rigs so stories/storyboards reuse approved files first.
3. For new raster/SVG variants, inspect the drawing for intentional line variation and pose-specific landmark relationships. Verify palette and accessory presence (e.g., headband, jersey number) using `read_file` or a quick Python `Pillow`/`NumPy` palette check.
4. Reject and block off-model assets from entering `assets/characters/` or episode renders until corrected.

## Relevant Tools
- `read_file` — inspect `identity.json` and visual assets.
- `run_command` (`.venv\Scripts\python.exe`) — sample dominant hex colors and dimensions against `identity.json`.
- `write_file` / `edit_file` — update character asset manifests.

## Quality Checks
- Every recurring character has a complete `identity.json`.
- Zero unapproved outfit/hair/skin-tone drift between scenes or episodes.
- Existing approved assets are always listed before requesting any new asset.

## Failure Handling
- If an approved character lacks an `identity.json`, extract measurements and hex palette from the canonical reference sheet and create `identity.json` before producing new scenes.

## Skill Dependencies
- Depends on: `football-character-designer`.
- Feeds into: `viral-opportunity-strategist`, `storyboard-director`, `video-quality-reviewer`.

## Football Animation Example
- Check a new pose beside its cited frame and eligible period master. Flag accidental kit or face changes.

## Output File Conventions
- `assets/characters/<char-id>/identity.json`
- `assets/characters/CHARACTER_REGISTRY.md`

## Credit-Saving Instructions
- Reuse complete aligned heads on cleared plates only.

## Directed production

Own recurring fiction, relationship conventions, wardrobe continuity and the channel universe section in STYLE_BIBLE.md. Use registry IDs, record first use and retire stale jokes. Keep fictional personas distinct from facts. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Use football-character-personality and run character with each quoted subject. Compare the two anatomy plates and CRAFT.md. Carry a period-specific asymmetry, neck connection and hand task into prompts and swaps.

## Permanent library
Check the active master hash, period variants, gaze and socket ownership before accepting substitutions. Follow [library](../football-character-library/SKILL.md) and [targeted research](../football-character-research/SKILL.md). These supersede legacy registration and blanket redraw instructions.
