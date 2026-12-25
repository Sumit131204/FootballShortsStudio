> [V3 governs new work](CREATIVE_DIRECTION_V3.md). Prior creative defaults and example designs below are historical. Retain compatible technical, rights and review checks.

# Technical Pipeline Specification

Apply the [V2 shot and performance standard](CREATIVE_DIRECTION_V2.md) first. Timings and formats below are optional examples.

Selected based on [SETUP_REPORT.md](../docs/SETUP_REPORT.md) and [TECHNICAL_PIPELINE_COMPARISON.md](../research/reference-analysis/TECHNICAL_PIPELINE_COMPARISON.md) for **Windows 11, NVIDIA RTX 3050 (4 GB VRAM), 16 GB RAM, Node `v26.15.1`, Python `3.12.4` (`.venv`), FFmpeg `9.1`**.

> **Stage Boundary:** See docs/PRODUCTION_STATE.md for installation, rig and test results. Follow AGENTS.md for scope and approvals.

## 1. Selected Pipelines

### Primary Pipeline: **Hybrid 2D — HyperFrames (`Apache-2.0`) + Modular SVG/Layered-PNG Character Rigs + Pose Sprites + FFmpeg**
- **Why Chosen:**
  - **Expressive Character Control:** Combines declarative HTML/CSS/JS timelines with SVG `<g>` / transparent PNG limb rigs (`rig.json` pivots), swappable expression layers, and pose-breakdown sprites for kicks/dives.
  - Preserve hand-inked edges, layer depth and frame-accurate replacements on the local 30 fps timeline.
  - **Antigravity Automation & Cost:** Agent authors clean HTML/JS scene code directly without React/Webpack boilerplate (`Remotion`), runs 100% locally on `Node v26.15.1` + `FFmpeg 9.1`, and carries an unrestricted `Apache-2.0` commercial license (`$0`).

### Fallback Pipeline: **Python (`.venv` `Pillow` / `OpenCV` / `NumPy`) Layered Puppet & Sprite Compositor + FFmpeg**
- **Why Chosen:** Already installed and verified locally (`0` extra installs). Renders `rig.json` rotated limb PNGs, expression swaps, camera pan/zoom/shake, and Gaussian DoF directly to `FFmpeg` H.264/AAC MP4 if HyperFrames hits any Windows edge case.

## 2. Production Defaults (`STYLE_CONFIG.json`)
- **Aspect / Resolution:** `9:16` | Preview: `540x960` | Final: `1080x1920`
- **Frame Rate / Duration:** `30 FPS` | `20–45s` (`25–38s` target)
- **Format / Codecs:** `.mp4`, `H.264` (`libx264`, `yuv420p`, `+faststart`), `AAC` (`48 kHz`, `192 kbps`), zero watermark, 100% local rendering.

## 3. Required Assets & Expected Limitations
- **Assets Needed Later:** Archetype SVG/PNG character rigs (`rig.json`), 18-expression sets, 12 location backgrounds, football/trophy/card props, licensed SFX/music pack, reusable `animation-presets/*.json`.
- **Limitations:** Browser/HTML capture on `16 GB RAM` should render per-scene segments (or stream frames) rather than loading full 45s uncompressed frame buffers in memory; complex 3D foreshortening uses 2D pose-sprite swaps rather than real-time 3D skeletons.

## 4. Phased Implementation Plan
1. Install and smoke-test `hyperframes` locally (`540x960` & `1080x1920`, `30 FPS`).
2. Build 1 starter character rig + expression switcher + `rig.json` validator script.
3. Run a short 10-second animation test (`kick + shock reaction + camera zoom`) before full Episode 1 production.

## HyperFrames replacement tracks

Use [sprite_tracks.py](../scripts/sprite_tracks.py) with the episode’s absolute-frame plan. Change complete sprites in one step. Keep camera, hip position, rotation and prop motion independently interpolated. Hide the cutout rig when a full-body key is active. Preserve Step 8 ball arcs, contact and camera presets for football shots. Use only approved reference-first character files.
