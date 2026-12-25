# Technical Animation Pipeline Comparison

Evaluated against `docs/SETUP_REPORT.md` hardware (**Windows 11, NVIDIA RTX 3050 4 GB VRAM, 16 GB RAM, Node `v26.15.1`, Python `3.12.4` `.venv` with Pillow/OpenCV/NumPy, FFmpeg `9.1`**, zero mandatory paid spend).

> Note: Items 1–3 are **rendering/composition engines**, items 4–5 are **2D asset/animation techniques** that run *inside* an engine, and item 6 is a standalone 2D/3D DCC suite.

| Approach | Type | Expressive 2D & Facial/Limb Rig | Football Action & Camera | Audio Sync | Antigravity Automation | Local Win / RTX 3050 / 16GB | Commercial Licence & Cost | Speed & Setup |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **1. HyperFrames** (`heygen-com/hyperframes`) | HTML/CSS/JS-to-MP4 Engine | High when paired with SVG/PNG puppet rigs (`<g>` transforms + expression swaps) | Native CSS/JS keyframes, camera pan/zoom/shake, `filter: blur()` DoF | Native (`data-has-audio`, `data-volume`) + FFmpeg mux | **Excellent** (pure declarative HTML/JS files written by agent, CLI render) | Yes (`Node v26.15.1` >= v22 + `FFmpeg 9.1` ready; low VRAM) | **Apache-2.0** ($0) | Fast setup (`npx hyperframes`); deterministic frame render |
| **2. Remotion** | React-to-MP4 Engine | High with SVG/PNG rigs | Great frame-accurate React interpolation & camera containers | Native `<Audio>` sync | Good (requires React project scaffolding/bundler overhead) | Yes | **Free for individuals / small teams (<4 ppl)** (restrictive at scale) | Heavier (`node_modules` + Webpack/Vite build) |
| **3. HTML/SVG + GSAP (+ Playwright + FFmpeg)** | Web Animation + Frame Capture | **Very High** — GSAP timelines excel at squash/stretch, anticipation, stagger, follow-through | Full 2D camera rig, DoF blur, particles, radial whip via CSS/Canvas | Mix via `FFmpeg` (`master_mix.wav`) synced to `30fps` frame timestamps | **Excellent** (single standalone `.html` + Python/Playwright frame capture + `FFmpeg`) | Yes (lightweight browser capture, streams directly to FFmpeg) | HTML/FFmpeg $0; **Caveat:** GSAP standard license is free for non-paid/free content, check commercial terms for monetized plugins | Needs Playwright install (`pip`/`npm`), zero bundler bloat |
| **4. Layered PNG Puppet Animation** | Asset Technique (Python Pillow/OpenCV or HTML/SVG) | Good (`rig.json` joint pivots + mouth/eye PNG swaps); crisp cel-art look | Works inside HyperFrames, HTML/SVG, or Python compositor | Via host engine or `FFmpeg` | **Excellent** (Python `.venv` Pillow/OpenCV/NumPy already installed!) | Ultra-lightweight on RTX 3050 / 16 GB RAM | $0 (MIT/Apache/BSD) | Already ready locally (`0` extra installs) |
| **5. Sprite-Based Animation** | Asset Technique (pre-drawn frame sheets) | Limited unless many frames drawn; great for FX (dust, tears, ball spin, smears) | Ideal hybrid for kicks/dives/smear frames | Via host engine | Easy | Very fast | $0 | Best used *inside* #1 or #3 for FX/smears |
| **6. Blender Grease Pencil** | Full 3D/2D DCC App | Highest hand-drawn freedom | True 3D camera parallax & strokes | Built-in VSE | **Weak** (heavy GUI app, complex headless Python API, large install) | Runs on RTX 3050, but explicitly deferred per `AGENTS.md` | GPL ($0) | Heavy install + steep pipeline overhead |

## Recommendation (Deferred Installation Until Stage Approval)

### Primary Recommended Pipeline: **HyperFrames + Modular SVG/Layered-PNG Puppet Rigs (with Sprite FX)**
- **Why:**
  1. **Zero bundler bloat & Antigravity-native:** Agent generates clean HTML/CSS/SVG/JS timelines directly using your existing `Node v26.15.1` + `FFmpeg 9.1` without building a React app.
  2. **Unrestricted Commercial Licence:** `Apache-2.0` (no team-size revenue thresholds like Remotion).
  3. **Matches Reference Craft:** Native support for vector SVG/PNG layered rigs (clean 4px ink + 2-tone cel shading), CSS/SVG Gaussian DoF blur (`Ref 01`), smooth long background pans (`Ref 02`), volumetric gradient beams + dust particles (`Ref 02`), and deterministic `1080x1920 @ 30fps` rendering with native audio sync.

### Fallback Pipeline: **Python (`.venv` Pillow/OpenCV/NumPy) + FFmpeg Layered Compositor** *(or Headless HTML/SVG + Playwright Capture + FFmpeg)*
- **Why:** Uses tools **already installed and verified** in `.venv` + `FFmpeg 9.1` with zero new dependencies if HyperFrames hits any Windows edge case; easily renders `rig.json` rotated PNG limbs, expression swaps, camera pan/zoom/shake, and DoF blur directly to H.264 MP4.
