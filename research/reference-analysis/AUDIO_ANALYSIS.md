# Audio Analysis

> **Measurement Boundary:** Stream specs (`44.1 kHz stereo AAC`), overall volume (`volumedetect`), silence detection (`silencedetect`), and 1-second RMS loudness envelopes (`dBFS`) were measured directly via `FFmpeg`/`FFprobe`/`NumPy`. Exact song titles, lyrics, and individual SFX identities were **not** played back or audio-transcribed (`Not Verified by Audio Playback`).

## Measured Audio Profiles

### Reference 01 (`29.02s`)
- **Stream:** `AAC`, `44100 Hz`, `stereo`, `~128 kbps`
- **Loudness:** `mean_volume: -9.3 dB`, `max_volume: 0.0 dB` (heavily mastered/loud, zero gaps `>=0.2s` below `-35 dB` until final fade)
- **Measured 1s RMS Envelope Highlights:**
  - `0–3s` (`-9.9` → `-6.5 dB`): High-energy opening impact
  - `6s` (`-22.3 dB`): Sharp `-15 dB` comedy dip during Argentina pile-up entry
  - `11–13s` (`-8.1` → `-7.8 dB`): Loud swell across the radial whip transition
  - `22s` (`-14.6 dB`): Brief comedic dip aligned to `#21` kick/reaction beat
  - `26s` (`-8.2 dB`) → `28–29s` (`-17.9` → `-180.0 dB`): Climax surge into black end-fade

### Reference 02 (`48.99s`)
- **Stream:** `AAC`, `44100 Hz`, `stereo`, `~128 kbps`
- **Loudness:** `mean_volume: -14.3 dB`, `max_volume: -4.5 dB`
- **Silence Interval:** `0.000–0.269s` (`0.269s` below `-35 dB` at opening fade-in)
- **Measured 1s RMS Envelope Highlights:**
  - `1–14s` (`-17.8` to `-16.4 dB`): Steady tense underscore across the corridor pan
  - `15–16s` (`-13.4` / `-14.3 dB`): Energy lift leading into the Vozinha reveal
  - `26–28s` (`-19.6` to `-18.4 dB`): Intentional quiet dip as Vozinha turns smiling
  - `30–48s` (`-12.4` to `-13.4 dB`): Sustained `+5 dB` jump into match broadcast segment

## Reusable Original / Licensed Audio Strategy
**Strict Rule:** Never extract or reuse audio from either reference Short.
Instead, build an original licensed studio kit:
1. **Loudness Target:** Normalize original mixes around `-12` to `-10 LUFS` (peaking `<= -1.0 dBTP` to prevent clipping).
2. **Dynamic Contrast:** Use deliberate `0.3–0.5s` volume dips or full silence cuts right before reaction punchlines (mirroring Ref 01's `6s`/`22s` and Ref 02's `26s` dips).
3. **Licensed Sources:**
   - **Music:** YouTube Audio Library (free, cleared for YouTube monetization), CC0 / CC-BY 4.0 tracks logged in `docs/ASSET_LICENSES.md`.
   - **SFX:** Procedural FFmpeg/Python synthesized whistles, thumps, whooshes, plus CC0 sports/comedy SFX packs (boings, crowd gasps, goalpost clangs).
   - **Optional Voices:** Only commercially cleared **Piper TTS** voice models (`MODEL_CARD` verified) or original mic recordings—never `edge-tts` for monetized Shorts.
