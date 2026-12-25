---
name: video-rendering-engineer
description: >-
  Renders local draft and final MP4 videos via the selected pipeline and FFmpeg
  targeting 1080x1920, 30 FPS, H.264, and AAC optimized for Windows (RTX 3050,
  16 GB RAM), then verifies streams with FFprobe.
---

# Video Rendering Engineer

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md). Follow render specs (`540x960` preview / `1080x1920` final) in [TECHNICAL_PIPELINE.md](../../../style-bibles/TECHNICAL_PIPELINE.md) and [STYLE_CONFIG.json](../../../style-bibles/STYLE_CONFIG.json).

## Activation Conditions
- Rendering a draft preview (`720x1280`) or final production Short (`1080x1920`) locally.
- Verifying encoded video/audio streams or diagnosing FFmpeg render errors.

## Required Inputs
- Edit timeline / scene frame sequence / HTML animation project + mixed audio track (`master_mix.wav`)
- Target mode: `draft` (`720x1280`, fast preset) or `final` (`1080x1920`, high quality)

## Expected Outputs
- Verified MP4 file (`episodes/<episode-slug>/renders/draft_*.mp4` or `exports/<episode-slug>.mp4`) plus `ffprobe` verification summary.

## Execution Procedure
1. Confirm output directory exists and disk space on `E:\` is sufficient.
2. Render frames via the chosen local engine (e.g., HyperFrames, Playwright capture, or Python/FFmpeg compositing) keeping memory usage safe for 16 GB RAM (stream frames via pipe or chunked PNG sequences instead of holding uncompressed frames in RAM).
3. Encode with `ffmpeg`:
   - **Final spec:** `-vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -crf 18 -preset slow -c:a aac -b:a 192k -ar 48000 -movflags +faststart`
   - (Optional RTX 3050 hardware acceleration `h264_nvenc` for fast drafts if verified, keeping `libx264` as deterministic high-quality final default).
4. Run `ffprobe -v error -show_entries stream=codec_name,codec_type,width,height,r_frame_rate,duration -of json <output.mp4>` to verify video (`h264`, `1080x1920`, `30/1`) and audio (`aac`, matching duration).
5. Spot-check rendered output by extracting 3–4 timestamped verification frames if needed.

## Relevant Tools
- `run_command` — `ffmpeg`, `ffprobe`, `.venv\Scripts\python.exe`, `npx hyperframes` (if selected).

## Quality Checks
- `ffprobe` confirms `h264`, `1080x1920` (final) or `720x1280` (draft), `30/1` FPS, `yuv420p`, `aac` audio stream, duration `20.0–45.0s`.
- Zero dropped/corrupt frames, black trailing frames, or A/V duration drift (`|video_dur - audio_dur| <= 0.1s`).

## Failure Handling
- If `libx264` or browser capture spikes RAM near 16 GB, close extra processes, render per-scene segments separately, and concat via FFmpeg `-f concat`.
- If `drawbox` or filter syntax fails, fix filter expression (e.g., use `overlay` with animated expressions) and rerun automatically.

## Skill Dependencies
- Depends on: `short-form-video-editor`, `football-audio-designer`.
- Feeds into: `video-quality-reviewer`, `cover-frame-designer`.

## Football Animation Example
- **Command:** Assemble 900 PNG frames (`30s @ 30fps`) + `master_mix.wav` into `exports/ep01_var_hat_offside.mp4` (`1080x1920`, `h264`, `aac`), verified by `ffprobe` (`duration=30.000000`).

## Output File Conventions
- Drafts: `episodes/<episode-slug>/renders/draft_720x1280.mp4`
- Finals: `exports/<episode-slug>.mp4`

## Credit-Saving Instructions
- All rendering executes 100% locally at zero AI credit cost; only log concise `ffprobe` summary lines rather than verbose FFmpeg progress stderr.

## Directed production

Run the local production compiler with one worker. Validate the current draft stamp before portrait output. Keep previews isolated and increase export version on repeats. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.
