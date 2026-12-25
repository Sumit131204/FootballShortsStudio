# Tools Catalog

Status of all evaluated free local tools for `FootballShortsStudio`.

## System & Core CLI Tools

| Tool | Status | Version | Path | Purpose | Licence | Source | Verification | Limitations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `node` | Installed | `v26.15.1` | `C:\Program Files\nodejs\node.exe` | JS runtime / animation tooling | MIT | Official Node.js | Verified (`node -v`) | Above Node 22+ requirement for HyperFrames |
| `npm` | Installed | `11.21.3` | `C:\Program Files\nodejs\npm.ps1` | Node package manager | Artistic-2.0 | Bundled with Node.js | Verified (`npm -v`) | — |
| `python` | Installed | `3.12.4` | `E:\annaconda\python.exe` | Scripting & asset processing | PSF | Anaconda | Verified (`python --version`) | System Python is Anaconda; project uses isolated `.venv` |
| `pip` | Installed | `25.3` | `E:\annaconda\Scripts\pip.exe` | Python package manager | MIT | Bundled with Python | Verified (`pip --version`) | — |
| `git` | Installed | `2.47.1.windows.2` | `C:\Program Files\Git\cmd\git.exe` | Version control | GPL-2.0 | Official Git for Windows | Verified (`git --version`) | — |
| `winget` | Installed | System | `C:\Users\sumit\AppData\Local\Microsoft\WindowsApps\winget.exe` | Windows package manager | MIT | Microsoft | Found on PATH | Recommended for installing missing system tools |
| `ffmpeg` | **Missing** | — | — | Video/audio encoding & rendering | LGPL/GPL | `winget install Gyan.FFmpeg` | Not found on PATH | Blocks Task 8 rendering test and HyperFrames rendering |
| `ffprobe` | **Missing** | — | — | Media stream inspection | LGPL/GPL | Bundled with `Gyan.FFmpeg` | Not found on PATH | Blocks Task 8 verification |
| `yt-dlp` | **Missing** | — | — | Reference video downloader | Unlicense | `winget install yt-dlp.yt-dlp` | Not found on PATH | Needed only when downloading approved references |
| `playwright` | **Missing** | — | — | Browser automation / frame capture | Apache-2.0 | `npm` / `pip` | Not found on PATH | Not yet installed |

## Project Python Virtual Environment (`.venv`)

| Library | Status | Version | Purpose | Licence | Verification |
| --- | --- | --- | --- | --- | --- |
| `pillow` | Installed | `13.0.0` | Image manipulation & compositing | HPND | Installed in `.venv` |
| `opencv-python` | Installed | `5.1.0.95` | Frame/video processing | Apache-2.0 | Installed in `.venv` |
| `numpy` | Installed | `2.5.5` | Array/image math | BSD-3-Clause | Installed in `.venv` |

## Candidate Animation Engines (Not Installed — Pending Reference Analysis)

| Engine | Repo / Source | Licence | Windows | Node Req. | Notes |
| --- | --- | --- | --- | --- | --- |
| **HyperFrames** | `heygen-com/hyperframes` (`npm i hyperframes` / `npx hyperframes`) | Apache-2.0 | Yes | Node `>=22` (22.19+) | Deterministic HTML/CSS/JS-to-MP4; supports PNG, SVG, audio sync (`data-has-audio`, `data-volume`), vertical `1080x1920`. Requires `FFmpeg` on PATH. |
| **Remotion** | `remotion-dev/remotion` | Custom / free for individuals & small teams | Yes | Node LTS | React-based programmatic video; strong alternative if React workflow is preferred. |
| **HTML/SVG + Frame Capture** | Custom + Playwright + FFmpeg | Open | Yes | Node or Python | Lightweight zero-framework fallback. |
| **FFmpeg** | `Gyan.FFmpeg` | LGPL/GPL | Yes | None | Required regardless of engine for final H.264 MP4 encoding. |

## Optional Audio Tools (Not Installed — No Models Downloaded)

| Tool | Offline | Licence | Commercial Use Notes |
| --- | --- | --- | --- |
| **Piper TTS** | Yes (100% local ONNX) | MIT (`rhasspy/piper`) / GPL-3.0 (`OHF-Voice/piper1-gpl`) | Safe if **both** engine license and specific voice `MODEL_CARD` license allow commercial use (some voices have non-commercial training data). |
| **Edge TTS** (`edge-tts`) | **No** (requires internet) | GPL-3.0 (wrapper) | Uses Microsoft Edge's consumer Read Aloud endpoint. High risk / not officially permitted for commercial use (Microsoft offers Azure AI Speech for commercial use). |
