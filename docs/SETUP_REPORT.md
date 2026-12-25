# Environment Setup Report

Date: 2026-12-24

## 1. System Inspection

- **OS:** Windows 11 (`Windows-11-10.0.26200-SP0`)
- **CPU:** 12 logical cores (`AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD`)
- **RAM:** 16 GB (per user hardware baseline; CIM query unavailable in sandbox)
- **GPU:** `NVIDIA GeForce RTX 3050 Laptop GPU`
- **GPU VRAM:** `4096 MiB` total (`3962 MiB` free)
- **NVIDIA Driver:** `610.62`
- **Disk Space:**
  - `E:\` — `88.8 GB` free / `106.1 GB` total
  - `C:\` — `59.2 GB` free / `373.0 GB` total
- **Package Managers:** `winget` available (`C:\Users\sumit\AppData\Local\Microsoft\WindowsApps\winget.exe`). `choco`, `scoop`, `pnpm`, `yarn` not found.

## 2. Existing Tools Check

- **Installed & verified:**
  - `node`: `v26.15.1` (`C:\Program Files\nodejs\node.exe`)
  - `npm`: `11.21.3` (`C:\Program Files\nodejs\npm.ps1`)
  - `python`: `3.12.4` (`E:\annaconda\python.exe`)
  - `pip`: `25.3` (`E:\annaconda\Scripts\pip.exe`)
  - `git`: `2.47.1.windows.2` (`C:\Program Files\Git\cmd\git.exe`)
  - `ffmpeg` & `ffprobe`: `9.1-full_build` (installed via `winget install --id Gyan.FFmpeg -e`)
  - `yt-dlp`: `2026.12.12` (installed via `winget install --id yt-dlp.yt-dlp -e`, with `Deno 2.9.10` dependency)
- **Optional / Not installed:**
  - `playwright`: not installed yet

## 3. Python Virtual Environment (`.venv`)

- Created isolated `.venv` using Python `3.12.4`.
- Installed and import-verified:
  - `Pillow`: `13.0.0`
  - `OpenCV`: `5.1.0` (`opencv-python 5.1.0.95`)
  - `NumPy`: `2.5.5`
- No heavy ML frameworks or large models installed.

## 4. Animation Engine Investigation (HyperFrames)

- **Repository:** `https://github.com/heygen-com/hyperframes`
- **CLI / Package:** `hyperframes` (`npm i hyperframes` / `npx hyperframes`)
- **Licence:** Apache-2.0 (free, open-source, suitable for commercial use)
- **Windows Compatibility:** Yes (CLI + cross-platform desktop Studio)
- **Node.js Requirement:** Node `>=22` (22.19+) — **satisfied** by installed `v26.15.1`
- **Asset Support:** Standard HTML/CSS/JS; supports SVG, PNG, and native audio mixing/sync (`data-has-audio`, `data-volume`)
- **Vertical Video:** Supported (`1080x1920` via composition dimensions/CSS)
- **External Dependency:** Requires `FFmpeg` on system PATH for MP4 rendering.
- **Alternatives Documented:** Remotion, HTML/SVG + browser frame capture, FFmpeg.
- **Status:** Not installed yet; awaiting approval and reference Shorts analysis before finalizing.

## 5. Browser Testing

- `playwright` is not installed on PATH.
- Not installed yet pending approval of missing dependencies.

## 6. Optional Audio Tools

- **Piper TTS:** 100% offline local ONNX TTS; Windows-compatible; commercial use requires verifying both engine license (`MIT`/`GPL-3.0`) and each voice model's `MODEL_CARD`.
- **Edge TTS (`edge-tts`):** Requires internet (uses Microsoft Edge consumer endpoint); GPL-3.0 wrapper, but commercial use is **not officially permitted** by Microsoft's consumer service terms.
- No voice models downloaded.

## 7. Antigravity Capability Verification

See [ANTIGRAVITY_CAPABILITIES.md](ANTIGRAVITY_CAPABILITIES.md).

## 8. Basic Rendering Smoke Test (`exports/setup_test.mp4`)

- **Result:** **PASS**
- **FFprobe Output:** `codec_name=h264`, `width=720`, `height=1280`, `r_frame_rate=30/1`, `duration=3.000000` (14 KiB, moving white square over green background).
