---
name: cover-frame-designer
description: >-
  Identifies and designs high-contrast, expressive YouTube Shorts cover frames
  from rendered episodes with strong focal clarity, minimal text, and zero
  misleading imagery.
---

# Cover Frame Designer

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- Selecting or designing the Shorts cover frame (custom frame selection inside YouTube Studio mobile or thumbnail preview) after `exports/<episode-slug>.mp4` is rendered.

## Required Inputs
- Final rendered Short `exports/<episode-slug>.mp4` and `episodes/<episode-slug>/story.md`

## Expected Outputs
- 2–3 candidate cover frame PNGs (`1080x1920`) and a brief selection note in `episodes/<episode-slug>/covers/`.

## Execution Procedure
1. Inspect `story.md` for the peak facial reaction, dramatic clash, or absurd visual hook frame.
2. Extract candidate timestamps from `exports/<episode-slug>.mp4` using `ffmpeg` into `episodes/<episode-slug>/covers/`.
3. Inspect candidates via `read_file` for silhouette contrast, readable emotion at tiny phone-feed size, and clean composition inside center-square/vertical crop zones.
4. Optionally generate a subtle clean graphic overlay or 2–3 word reaction badge via `Pillow` (never cluttered paragraphs or fake blood/clickbait arrows).
5. Recommend the #1 cover frame (or exact timestamp to select in YouTube Shorts frame picker).

## Relevant Tools
- `run_command` — `ffmpeg` frame extraction + `.venv\Scripts\python.exe` (`Pillow`) if adding clean contrast/title badge.
- `read_file` — visually inspect extracted candidate cover PNGs.
- `write_file` — save selection rationale.

## Quality Checks
- Subject face/expression is crisp, high-contrast, and centered away from Shorts UI overlays.
- Accurately represents a moment inside the Short (zero clickbait deception).

## Failure Handling
- If motion blur softens the peak reaction frame, inspect ±3 adjacent frames with `ffmpeg` and pick the sharpest key pose.

## Skill Dependencies
- Depends on: `video-rendering-engineer`.
- Feeds into: `video-quality-reviewer`, `football-production-orchestrator`.

## Football Animation Example
- **Input:** `exports/ep01.mp4` (`30s`).
- **Output:** Extracted frames at `0:02.1`, `0:14.8`, and `0:27.4`; selected `0:27.4` (wide-eyed referee holding TWO red cards while sweating) as the clearest thumbnail/cover frame.

## Output File Conventions
- `episodes/<episode-slug>/covers/cover_opt1.png`, `cover_notes.md`

## Credit-Saving Instructions
- Extract existing rendered video frames locally with `ffmpeg` (zero AI image credits) before ever considering custom cover artwork.
