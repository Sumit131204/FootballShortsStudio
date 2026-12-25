# Character Design Analysis

Based directly on inspected high-resolution frames (`reference-01/sec_005.png`, `sec_019.png`; `reference-02/sec_003.png`, `sec_028.png`) and both 1-FPS contact sheets.

## Observed Proportions & Anatomy
- **Head-to-Body Ratio (Variable by Archetype):**
  - Stocky / agile players (Messi, Garnacho, Bernardo): `~1:2.3` to `1:2.7` (oversized head = instant emotion readability on phones).
  - Tall / lanky players (Ronaldo, Rodri, Vozinha): `~1:3.5` to `1:4.2` (elongated neck/torso/legs contrast sharply next to shorter players).
- **Body & Limbs:** Simplified tubular arms/legs with slightly tapered wrists/ankles; minimal elbow/knee joint clutter (`sec_003.png` shows clean knee-cap ticks).
- **Hands & Feet:** Rounded 4–5 finger cartoon mitten hands (`sec_005.png`, `sec_019.png`, `sec_028.png` goalkeeper gloves); oversized bulbous boots with bold sole/stud blocks so kicks and standing poses anchor cleanly.

## Facial Caricature & Recognizability
- **Eyes:** Large white sclera, heavy round black pupils, tiny crisp white catchlight dot; curved closed-arc eyelids for crying (`sec_003.png` Mbappé). Thick expressive eyebrows carry half the emotion.
- **Mouths & Teeth:** Bold comic shapes—wide upper-tooth grins (`sec_003.png`, `sec_028.png`), exaggerated open screaming/laughing jaws with oversized red tongues (`sec_019.png`), and slumped downturned frowns.
- **Noses & Ears:** Signature caricature anchors—e.g., bright pink bulbous nose on Messi (`sec_005.png`, `sec_003.png`), prominent ears with simple inner spiral strokes, exaggerated jaw/chin/cheekbone lines.
- **Hair & Facial Hair:** Sharp silhouette hair blocks with faded side temples (greyish fade tone) and jagged/zig-zag curl clusters (`sec_019.png`, `sec_028.png`), plus stylized stubble dots/beards.

## Line Art, Color & Shading
- **Outline Thickness:** Consistent bold dark brown/black outer contour (`~3–5px` at `1080p`), paired with thinner `~1.5–2px` interior lines for facial creases, teeth, muscles, and kit seams.
- **Shading:** Clean **2-tone flat cel shading**—base color + hard-edged shadow slice along the dark side, optional soft pink nose/cheek blush, and bright yellow outer glow (`#E9B13D`) to spotlight hero props (`#10` shirt).
- **Sampled Palettes (Measured via k-means):**
  - `Ref 01` Pitch/Argentina: `#00952B` (turf), `#329B98` (sky/stand), `#E9B13D` (gold/glow), `#F3DBCF` (skin/white), `#402F17` (dark hair/ink)
  - `Ref 01` Portugal Red: `#0B3616` (dark turf), `#B91300` / `#650900` (stadium red), `#E7B89F` (skin), `#F1BA37` (gold)
  - `Ref 02` Locker Corridor: `#414D6D` / `#404667` (slate doors), `#0F0E1C` (deep shadow), `#D38C6E` (skin), `#F6F7F6` (white kit), `#82221F` (Spain red)
  - `Ref 02` Sunset Reveal: `#425475` (shadow wall), `#BE5F2F` (sunset orange), `#E5A924` (keeper yellow), `#F9F6F4` (gloves/teeth)

## Silhouettes, Views & Consistency
- **Views Used:** Primarily **3/4 front** (`sec_003`, `sec_005`, `sec_019`, `sec_028`) and **pure back view** (`sec_020–025` Vozinha turnaround anticipation) with minimal full-side profiles.
- **Consistency Across Scenes:** Messi in `Ref 01` and `Ref 02` shares identical ear, nose, hair-fade, and eyebrow design language—showing how modular expression swaps keep characters locked across wildly different moods.

## Adapting Our Future Character Assets (`assets/characters/`)
Since no studio characters have been generated yet, we should design our future original cast with:
1. **3-Archetype Body Templates (`short_stocky`, `medium_athletic`, `tall_lanky`)** in layered SVG/PNG so proportions automatically create comedy contrast.
2. **Modular Head-Swap Rig:** Separate `head_base`, `eyes` (4 states), `mouth` (6+ comic shapes + tongue), `brows` (tiltable), and `hair_block`.
3. **2-Layer Cel Shading + Bold 4px Outline Spec** in `identity.json` so every character stays razor-sharp on `1080x1920` mobile screens.
