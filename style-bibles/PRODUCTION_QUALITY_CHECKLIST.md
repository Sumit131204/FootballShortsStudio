> [V3 governs new work](CREATIVE_DIRECTION_V3.md). Prior creative defaults and example designs below are historical. Retain compatible technical, rights and review checks.

# Production Quality Checklist

Pre-release gate for `video-quality-reviewer` and `copyright-and-licence-reviewer`.

## 1. Technical Specs (`FFprobe` Verified)
- [ ] Resolution: `1080x1920` (final) or `540x960` (preview)
- [ ] Frame rate: `30 FPS` constant (`30/1`), `yuv420p`, `H.264` (`libx264`), `+faststart`
- [ ] Duration: `20.0–45.0s` (exceptions explicitly documented)
- [ ] Audio: `AAC` `48 kHz`, peak `<= -1.0 dBTP` (`volumedetect`), zero A/V sync drift (`<= 0.1s`)
- [ ] Zero tool/app watermarks

## 2. Visual, Character & Continuity Checks
- [ ] First frame (`0.0s`) crisp, bright, and conflict-clear (no black fade-in)
- [ ] Compare characters beside cited frames for style and approved reference-first identities for continuity. Record gaps.
- [ ] Check [organic acting](FACIAL_EXPRESSION_GUIDE.md) across source, aligned drawing and decoded turns. Record the frame, actor side and muted read. Reject unintended smoothing, jitter, mirrored cues or mouth-only emotion.
- [ ] No floating limbs, broken joint pivots, transparent halos, or z-order clipping
- [ ] Faces, props, and optional captions sit cleanly inside `9:16` Shorts safe zones (`Y: 340–1180` faces, `Y: 1260–1440` captions, clear of right UI `X >= 910`)
- [ ] Active animation throughout (no frozen slideshow stretches `>3.0s`)

## 3. Story, Fact & Licensing Gate
- [ ] Apply [V2 scoring](CREATIVE_DIRECTION_V2.md) through Phase C. Cite timestamps, record separate feasibility and withhold totals for missing evidence.
- [ ] Real-world names/stats/dates verified (`football-fact-checker`); parody clearly marked `[FICTIONAL PARODY]`
- [ ] Zero competitor video/audio clips or broadcast match footage used
- [ ] Every external music track, SFX, font, and TTS voice model cleared for commercial YouTube monetization in `docs/ASSET_LICENSES.md`
