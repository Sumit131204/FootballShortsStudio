---
name: copyright-and-licence-reviewer
description: >-
  Tracks asset sources and commercial licences across music, SFX, fonts, images,
  and software, blocking unauthorized competitor footage, non-commercial assets,
  or impersonation/endorsement risks in an asset licence manifest.
---

# Copyright and Licence Reviewer

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- Adding any new third-party music, SFX, font, image, or tool to `assets/` or `scripts/`.
- Pre-release QA gate before finalizing `exports/<episode-slug>.mp4`.

## Required Inputs
- Episode asset list (`storyboard.json`, `audio_plan.json`, fonts/tools used) and `templates/LICENSE_MANIFEST.md` (or existing manifest).

## Expected Outputs
- Updated licence manifest (`docs/ASSET_LICENSES.md` or episode manifest) and clearance verdict (`CLEARED` / `BLOCKED`).

## Execution Procedure
1. Audit every external asset used (background music, SFX, fonts, graphics, TTS voice model `MODEL_CARD`, software renderers).
2. Verify explicit commercial-use permission (e.g., CC0, CC-BY 4.0 with required attribution text prepared, Apache-2.0, MIT, OFL-1.1, or original studio-created work).
3. Block any asset marked `Non-Commercial (NC)`, unknown source, scraped competitor video/audio, trademarked club crest/broadcast footage, or restricted TTS terms (such as Edge TTS for commercial monetization).
4. Check for misleading endorsement or deceptive real-person voice/likeness impersonation.
5. Record source URL, author, license name, attribution requirement, and verification date in the manifest.

## Relevant Tools
- `read_file` — inspect `audio_plan.json`, `storyboard.json`, and license manifest.
- `search_web` — verify software/font/audio model license terms if uncertain.
- `write_file` / `edit_file` — update asset license manifest.

## Quality Checks
- Zero uncleared or `Non-Commercial` assets in any export pipeline.
- Attribution lines (if CC-BY) are copied into `seo.md` description.

## Failure Handling
- If a font lacks verifiable commercial license info or audio has no applicable clearance under the episode audio authorization rules, immediately mark it `BLOCKED` and instruct `football-audio-designer` or `short-form-video-editor` to swap in a verified CC0/OFL/original replacement.

## Skill Dependencies
- Feeds into: `football-audio-designer`, `video-quality-reviewer`, `football-production-orchestrator`.

## Football Animation Example
- **Audit:** Episode draft uses `edge-tts` voice and an unknown `whistle.mp3`. Reviewer marks both `BLOCKED` (Edge TTS consumer ToS risk; unverified MP3 source) and clears replacement with a procedurally synthesized FFmpeg whistle + commercially cleared Piper `MODEL_CARD` voice.

## Output File Conventions
- Master manifest: `docs/ASSET_LICENSES.md`
- Episode check: logged in `episodes/<episode-slug>/qa_report.md`

## Credit-Saving Instructions
- Maintain one central `docs/ASSET_LICENSES.md` so already-cleared reusable assets pass instantly without re-checking every episode.


## Episode audio authorization

Record independently verified evidence, USER-VERIFIED AND APPROVED FOR EPISODE USE, UNVERIFIED and KNOWN USAGE RESTRICTION separately. Use scripts/audio_rights.py with audio/user_rights.json. Record filename, SHA-256, episode, scope and evidence, plus any known conflicts. Reuse existing applicable user confirmation for unchanged files in that episode. Independent verification is a separate claim. Never infer license terms, attribution, authors or URLs from a filename. Known conflicts take priority. Leave unverified files out until cleared. Do not carry a user approval into a new episode. List actual cues and reasons for unused files. Preserve the originals.
