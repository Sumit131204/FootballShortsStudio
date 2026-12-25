> [V3 governs new work](CREATIVE_DIRECTION_V3.md). Prior creative defaults and example designs below are historical. Retain compatible technical, rights and review checks.

# Camera and Composition Guide

Apply the [V2 shot and performance standard](CREATIVE_DIRECTION_V2.md) first. Timings and formats below are optional examples.

## 1. Vertical 9:16 Safe Zones (`1080x1920`)
Based on `STYLE_CONFIG.json` (`1080x1920` canvas):
- **Hero Action & Faces (`Y: 340–1180 px`):** Keep faces, eye-lines, trophies, and physical gags inside the central safe band.
- **Top Margin (`0–180 px`):** Avoid critical faces/text (channel logo/UI edge).
- **Bottom Reserved (`1460–1920 px`):** Covered by YouTube Shorts title, channel handle, and audio ticker—place only turf/floor or secondary lower props here.
- **Right Reserved (`X: 910–1080 px`):** Covered by Like/Comment/Share/Remix icons—never place key reaction faces or captions flush right.
- **Caption Band (`Y: 1260–1440 px`, centered `X: 90–910 px`):** Clean, high-contrast optional text zone.

## 2. Shot Grammar & Camera Rules

| Shot / Move | When to Use | When to Avoid | Technical Spec |
| --- | --- | --- | --- |
| **Wide Shot** | Establish pitch chaos, team lineup, corridor scale (`Ref 01/02`) | Long dialogue or subtle facial sarcasm | Full character feet-to-head + `20%` headroom |
| **Medium Shot** | 2-character interactions, jersey reveals, keeper dives | Tiny background detail gags | Waist/knees-up, clear arm gestures |
| **Close-Up** | Reaction punchlines, smirk/shock, dialogue beat | Fast full-body sprints | Chest-up inside `Y: 340–1100` |
| **Extreme Close-Up** | Sweat drops, narrowing eyes, whistle to lips, penalty tension | More than `1.5s` consecutively without payoff | Eyes/nose/mouth fill width (`1.4–1.8x` crisp vector scale) |
| **Reaction Shot** | `0.3–0.8s` cut immediately after a blunder or boast | Unmotivated cuts away from main gag | Hard cut on action or audio sting |
| **Camera Tracking** | Follow ball flight or sprinting striker across pitch | Jittery tracking on tiny micro-steps | Smooth ease-in-out matched to subject velocity |
| **Zoom-In (Punch / Slow)** | Snap `3–5 frame` punch-in for shock; slow `2s` creep for dread | Constant pulsing zooms ("Ken Burns" slideshow feel) | Anchor transform-origin directly on character eyes |
| **Zoom-Out** | Reveal absurd bigger picture (e.g., teammates swarming `Ref 01`) | Ending a climax flatly | Pull out `1.3x → 1.0x` over `0.4–0.8s` |
| **Camera Pan** | Reveal lineup of characters/locker doors (`Ref 02` corridor) | Rapid back-and-forth whipping that blurs faces | Constant smooth linear/ease pan across painted panorama |
| **Camera Shake** | Goalpost clang, rocket shot, furious stomp, crowd roar | Continuous handheld wobble during calm dialogue | Decaying `±14–22px` oscillation over `0.15–0.30s` |
| **Dramatic / Comedic Reveal** | Pan off opponent onto grinning underdog (`Ref 02`) or hidden gag prop | Overusing wipe transitions | Hard cut or directional pan reveal |
| **Static Camera** | **Default for physical slapstick & awkward pauses** | Long >3.5s scenes with zero internal character motion | Locked frame lets character acting & timing carry the laugh |
