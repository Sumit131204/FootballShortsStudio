# Animation Reverse Engineering

Distinguishes **directly observed visual motion** (from 1-FPS and scene-cut frames) from **inferred implementation methods**. We do not claim to know the original creator's internal software stack.

## Observed Techniques vs. Inferred Methods

| Technique | Directly Observed Evidence | Inferred Method / Practical Free Local Equivalent |
| --- | --- | --- |
| **Pose-Based & Layered Puppet Animation** | Characters hold clean vector/cel silhouettes while arms, heads, and legs pivot smoothly between distinct poses (`Ref 01` `04–11s`, `16–22s`; `Ref 02` `26–30s`). | Layered rigged parts (torso + separate head + pivoted limbs) + keyframed rotation/ease curves (**HyperFrames / GSAP / HTML-SVG** or **layered PNG rigs**). |
| **Facial Expression Swaps** | Eyes switch between wide open, squinting, and crying arcs (`Ref 02` `03s`); mouths snap between closed grins and huge open tongue shapes (`Ref 01` `19s`). | Swappable `eyes` & `mouth` sprite/SVG layers keyed to beat/audio frames (requires zero complex lip-sync phoneme rigs for non-dialogue comedy). |
| **Turnaround / Pose Hold Reveals** | `Ref 02` (`18s–25s`) holds Vozinha in back view before snapping into a dramatic 3/4 chest-out grinning pose (`26s–30s`). | **Pose-to-pose switch** (back-rig layer → 3/4-rig layer) + subtle breathing/arm-flex micro-ease, avoiding expensive full 3D frame-by-frame rotation. |
| **Crowd & Overlapping Slapstick** | `Ref 01` (`06s–11s`) has 6+ players jumping, piling, and one hanging upside down on ropes from the top border. | Reusable looped bounce/wave cycles offset in time (`animation-delay`) on multiple z-layered characters. |
| **Radial Zoom & DoF Blur** | `Ref 01` `11.88s` shows radial whip blur (`contact_sheet_scenes.png` #4); `sec_019.png` blurs background crowd cleanly behind crisp foreground duo. | CSS/SVG `filter: blur(...)` or FFmpeg `boxblur`/`gblur` + radial zoom transition between scenes. |
| **Atmospheric Particles & Light Shafts** | `Ref 02` (`26s–30s`, `sec_028.png`) displays diagonal light beam + floating dust motes behind Vozinha. | Lightweight HTML/Canvas or SVG animated circle particles (`opacity` + slow Y-drift) over a semi-transparent linear gradient beam. |
| **Props & Secondary Motion** | Glowing `#10` shirt (`Ref 01` `05s`), tossed `#7` shirt arcing upward (`27s`), crying tear streaks (`Ref 02` `03s`). | Independent prop layer with parabolic arc + `scale` squash-and-stretch / outer glow filter. |

## Actions Required for Our Football Channel & Practical Implementation
- **Walking / Running / Jumping / Kicking / Falling / Celebrating / Crying / Laughing:**
  - Achieve cleanly via **modular 2D skeletal/puppet rigs** (HTML/SVG or layered PNG parts with `rig.json` joint pivots) combined with **pose-swap breakdowns** for extreme actions (like diving saves or flying kicks).
  - Add **anticipation** (0.15–0.25s crouch/wind-up), **squash & stretch** (10–20% volume-preserving scale pop on impacts and surprise reactions), **follow-through** (overshooting and settling back), and **snappy pose holds** (`0.4–1.0s` stillness on comedic faces).
