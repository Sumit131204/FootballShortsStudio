---
name: reference-video-analyst
description: >-
  Analyzes authorized local reference videos and images using FFmpeg and
  visual inspection to measure pacing, proportions, camera motion, and audio,
  producing reusable style reports without fabricating uninspected observations.
---

# Reference Video Analyst

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets.

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- User explicitly authorizes analyzing reference videos (e.g., `docs/REFERENCE_LINKS.md` or clips in `references/videos/`).
- Creating or updating a style bible before character design and animation engine selection.

## Required Inputs
- Authorized video URLs or local files in `references/videos/` / `references/images/`.
- Explicit user authorization to download/analyze references if not already local.

## Expected Outputs
- Extracted frames and contact sheets in `references/images/<ref-slug>/`.
- A structured analysis report in `style-bibles/<ref-slug>_analysis.md` separating **Measured Findings** from **Subjective Style Observations**.

## Execution Procedure
1. Verify local files exist in `references/videos/` (or download only user-authorized references via `yt-dlp` into `references/videos/`).
2. Run `ffprobe` to record exact resolution, FPS, duration, video/audio codecs, and bitrate.
3. Use `ffmpeg` to extract scene/interval keyframes (e.g., `fps=1` or scene-change threshold) and generate a contact sheet PNG in `references/images/<ref-slug>/`.
4. Inspect extracted frames via `read_file` (image support) and inspect audio levels/silence intervals with `ffmpeg -af volumedetect` / `silencedetect`.
5. Document **Measured Findings** (duration, cut frequency, color palette, head-to-body ratio observed on frames, silence/SFX density) separately from **Subjective Observations** (humor style, expression exaggeration).
6. Never claim to have watched any video whose frames/audio were not directly inspected.

## Relevant Tools
- `run_command` — `yt-dlp`, `ffprobe`, `ffmpeg` (frame extraction, contact sheet tile filter, audio stats).
- `read_file` — inspect extracted frame PNGs and contact sheets.
- `write_file` — save analysis report to `style-bibles/`.

## Quality Checks
- Measured metrics match `ffprobe`/`ffmpeg` outputs verbatim.
- Contact sheets are readable and stored under `references/images/`.
- Clear separation between measured facts and creative interpretation.

## Failure Handling
- If `yt-dlp` fails due to network/geo-block/bot check, stop and report the exact error; ask user to place the authorized local file in `references/videos/`. Never bypass anti-bot protections.

## Skill Dependencies
- Feeds into: `football-character-designer`, `football-animation-director`, `camera-and-motion-designer`, `short-form-video-editor`.

## Football Animation Example
- **Input:** Authorized 32s reference Short in `references/videos/ref1.mp4`.
- **Output:** `ffprobe` confirms `1080x1920`, `30 fps`, `32.1s`; 16 extracted frames in a 4x4 contact sheet show ~2.1s average shot length and ~1:3 head-to-body caricature ratio, saved in `style-bibles/ref1_analysis.md`.

## Output File Conventions
- Frames: `references/images/<ref-slug>/frame_%03d.png` & `contact_sheet.png`
- Report: `style-bibles/<ref-slug>_analysis.md`

## Credit-Saving Instructions
- Extract a 4x4 or 5x4 contact sheet first rather than loading 30+ individual high-res frames into context; inspect individual frames only for key expression/rig details.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Use football-reference-intelligence for creative-v3. Run scripts/reference_index.py before analysis. Review pending IDs only and preserve earlier evidence.
