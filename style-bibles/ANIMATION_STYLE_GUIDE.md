> [V3 governs new work](CREATIVE_DIRECTION_V3.md). Prior creative defaults and example designs below are historical. Retain compatible technical, rights and review checks.

# Animation Style Guide

Apply the [V2 shot and performance standard](CREATIVE_DIRECTION_V2.md) first. Timings and formats below are optional examples.

Grounded in `[VERIFIED REF]` motion patterns from [ANIMATION_TECHNIQUES.md](../research/reference-analysis/ANIMATION_TECHNIQUES.md) and classical 2D animation principles.

## 1. Core 2D Movement Principles
- Hold deliberately for comedy or emotion. Move only when the audience needs a change. Reject passive sliding.
- Use hierarchical pivots and complete drawing replacements. Isolated facial parts require cleared bases.
- **Anticipation:** Precede kicks, jumps, turns, and scream reactions with a `0.12–0.25s` opposite wind-up (crouch before leap, leg pull-back before strike).
- **Squash & Stretch:** Apply volume-preserving scale pops (`scaleX * scaleY ≈ 1.0`, e.g., `0.86 / 1.16` on landing/takeoff, `1.12 / 0.89` on sudden shock pop) on characters and footballs.
- **Follow-Through & Secondary Motion:** Overshoot and settle (`2–4 frames`) on arms, torso lean, hair tufts, and kicked jerseys/balls.
- **Timing, Spacing & Holds:** Fast `3–5 frame` snap-ins (`cubic-bezier(0.2, 1.3, 0.4, 1)`) into `0.4–1.0s` comedic reaction holds.
- **Facial & Eye Life:** Natural blink every `2.5–4.0s` (`3-frame` close/open), quick pupil darts on suspicious/shock beats, and subtle head nod/tilt synced to emphasis or SFX.
- **Ball & Crowd Physics:** Footballs deform slightly along velocity on hard strikes and spin continuously; background crowds run staggered `animation-delay` bounce loops behind foreground DoF blur (`[VERIFIED REF]`).

## 2. Reusable Animation Presets (`animation-presets/`)

| Preset ID | Intended Use | Required Assets | Movement Characteristics | Suggested Timing (`30 FPS`) |
| --- | --- | --- | --- | --- |
| `preset_idle` | Standing wait / listening | Full rig + `eyes_blink` | Subtle `2–3%` chest Y-bob, slight arm hang sway, periodic blink | `1.5–2.0s` seamless loop |
| `preset_walk` | Casual stroll / ref strut | Full rig (`leg_l/r`, `arm_l/r`) | 4-pose stride cycle (contact, down, pass, up) + hip bob | `0.8s` per full 2-step cycle |
| `preset_run` | Pitch jog / chase | Full rig + `12°` lean | Snappier stride with higher knee lift & `35°` arm pump | `0.5s` per 2-step cycle |
| `preset_sprint` | Counter-attack / panic flee | Full rig + `22°` lean + dust sprite | Extreme forward tilt, wide leg extension, trailing dust puff | `0.33–0.4s` per cycle |
| `preset_kick` | Power strike / volley | Full rig + `ball` prop | `0.2s` plant & backswing → `0.1s` whip snap → `0.25s` follow-through | `0.55–0.7s` total |
| `preset_pass` | Crisp ground pass | Full rig + `ball` prop | Compact open-hip side-foot swing with gentle ball roll | `0.4–0.5s` total |
| `preset_shoot` | Penalty / long-shot blast | Full rig + `ball` + smear FX | Deep torso lean, full hip whip, `1.2x` ball stretch at launch | `0.6–0.8s` total |
| `preset_jump` | Header / dodge leap | Full rig | `0.15s` crouch squash → stretch launch → apex tuck → land squash | `0.65–0.9s` total |
| `preset_fall` | Tackle trip / slip | Full rig + `shocked` expr | Feet fly up, horizontal hang (`0.15s`), impact squash + bounce | `0.6–0.8s` total |
| `preset_slip` | Comedic banana-peel / mud slide | Full rig + sweat/motion lines | Rapid back-tilt windmill arms → tailbone thud + head spin | `0.7–0.9s` total |
| `preset_celebrate` | Goal / trophy victory | Full rig + `happy/laughing` + optional trophy | Knee-slide or fist-pump bounce + trophy overhead shake | `1.2–2.0s` loopable |
| `preset_laugh` | Taunting / locker joke | Rig + `laughing` expr | Head tilt back, `4-frame` shoulder/torso bounce, hand slap knee | `0.8–1.5s` loop |
| `preset_cry` | Defeat / heartbreak | Rig + `crying` expr + tear sprite | Slumped tremble + rhythmic tear stream emission | `1.0–2.0s` loop |
| `preset_point` | Blame / offside / callout | Rig + `angry/smirk` expr | Sharp shoulder/arm snap extension + `3-frame` overshoot | `0.4s` snap + hold |
| `preset_shrug` | Confusion / innocent act | Rig + `confused` expr | Palms flip up, shoulders hike to ears, `15°` head tilt | `0.45s` rise + `0.6s` hold |
| `preset_hug` | Brotherhood / reconciliation | 2 rigs + `happy/sad` | Mutual lean-in, arm wrap z-layer overlap, gentle pat cycle | `1.2–1.8s` |
| `preset_shock_react` | Sudden twist / own goal | Rig + `shocked` expr | `2-frame` `1.15x` pop + brow/jaw drop + tiny recoil back | `0.2s` pop + `0.6s` hold |
| `preset_angry_react` | Ref / miss outrage | Rig + `furious` expr + vein FX | Forward stomp + rapid `±3px` head/shoulder vibrate | `0.3s` slam + `0.8s` vibrate |
| `preset_facepalm` | Disbelief / cringe | Rig + `embarrassed/disappointed` | Arm arc up to forehead + `8°` slow head droop + sigh sag | `0.35s` slap + `0.7s` droop |

## Phase E 1.0

Use [acting and review](PHASE_E.md) for the shot contract, acting_beats, physical contact review and versioned learning after every pilot or completed Short.
