> [V3 governs new work](CREATIVE_DIRECTION_V3.md). Prior creative defaults and example designs below are historical. Retain compatible technical, rights and review checks.

# Audio and Editing Guide

> **Provisional Audio Note `[PROVISIONAL]`:** Reference audio tracks and SFX were not played back/transcribed during reference analysis; dynamic volume contrast rules below pair measured reference `dBFS` envelopes (`Ref 01` `-22.3 dB` comedy dip; `Ref 02` `-19.6 dB` pre-reveal dip) with standard original short-form mixing practice. Never reuse copyrighted reference audio.

## 1. Audio Standards
- **Music Beds:** Use YouTube Audio Library, CC0, or verified CC-BY 4.0 tracks logged in `docs/ASSET_LICENSES.md`. Duck music `-6` to `-10 dB` under key SFX/voices.
- **Crowd Ambience:** Subtle stadium murmur (`-24 dBFS` relative) or locker-room hum; swell smoothly on goal/celebration peaks.
- **Football & Comedy SFX:** Crisp referee whistles, leather ball kicks, net swish, goalpost clang, footsteps, cartoon *boings*, *whooshes*, and *record scratches*—synced within **`±1 frame` (`±33ms`)** of visual contact.
- **Emotional Audio & Strategic Silence:** Use sparse piano/strings for emotional arcs and drop **all** audio (`0.25–0.50s` silence) right before comedic punchlines or dramatic turns.
- **Character Reactions & Optional Voices:** Prefer universal grunts, gasps, laughs, and sighs over heavy dialogue. If speech is required, use original recordings or commercially cleared **Piper TTS** voices (`MODEL_CARD` verified)—never `edge-tts` on monetized uploads.
- **Mastering Levels:** Target `-12 LUFS` integrated loudness (`-14` to `-10` acceptable), `max_true_peak <= -1.0 dBTP`, `48 kHz` stereo AAC (`192 kbps`).

## 2. Editing & Caption Rules
- **Pacing & Cuts:** Target **2.0–3.5s** between visual beats (cuts, zooms, or tracking pans). Open immediately at `0.0s` with motion/conflict—avoid slow fade-ins (`Ref 02`'s `0.5s` dark fade reduced Hook Score).
- **Scene Transitions:** Hard cuts (`90%` default), radial zoom whip blur (`Ref 01` `11.88s` style) for major location/team flips, or directional pan reveals (`Ref 02` style). Avoid cheesy 3D star/page-turn wipes.
- **Captions:** Optional and minimal (only for punchlines or brief spoken reactions). Use bold sans-serif OFL/free fonts with `3px` dark outline, placed inside `Y: 1260–1440 px` (`1080x1920` safe band).
- **Preview First:** Always assemble and review `540x960` (`30 FPS`) fast previews before rendering `1080x1920` finals.
