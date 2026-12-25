# The Accidental Penalty Goal

From the studio root in PowerShell, rebuild both exports with one command.

```powershell
.\.venv\Scripts\python.exe -B episodes/animation-test-001/render.py
```

Use `--stage preview` or `--stage final` to rebuild one size. The default renders the preview first. The script replaces the named exports after checking each new encode. Use the installed local HyperFrames 0.10.67 CLI, Chrome, FFmpeg, FFprobe and studio Python with NumPy. Set HYPERFRAMES_BROWSER_PATH if Chrome is elsewhere. Chrome needs normal local cache access.

## Reuse

- [scene.py](scene.py) compiles the 540 × 960 scene template to a self-contained HTML composition in renders/composition. Coordinates start at the top left. The 300 sampled CSS transforms use clockwise angles and screen pixels. The portrait pass renders at double resolution.
- [Motion presets](../../animation-presets/penalty_motion.py) control the hip anchor, head, arm and leg rotations, expression timing and camera. The scene applies child transforms before their parents and scales the raised leg in the frontal run.
- [scenery.py](scenery.py) supplies the stadium, net, ball, impact star and temporary goalkeeper. Reuse the SVG functions directly. The keeper's two glove arms and head/body sprite have separate transforms.
- [sound.py](sound.py) builds a deterministic stereo effects bed at 48 kHz. Frame n starts at sample 1600 × n. Edit visual and audio event frames together.
- [render.py](render.py) captures the composition with one HyperFrames worker, muxes the synthesized WAV, normalizes loudness and checks streams. The generated HTML and intermediate videos are rebuildable.

## Asset manifest

| Material | Author and source | Use |
| --- | --- | --- |
| Nico Flint, front rig and three face swaps | FootballShortsStudio original [library entry](../../assets/characters/asset_manifest.json) | Provisional internal demo. Library release review pending |
| Keeper, stadium, net, ball, confetti and impact graphics | FootballShortsStudio with Codex, scenery.py and scene.py | Original demo assets. Keeper is a placeholder |
| Stadium, footfalls, skid, impacts, net, applause and crowd whistles | FootballShortsStudio with Codex, sound.py | Original local synthesis for studio reuse |
| Render and synthesis tools | HeyGen HyperFrames 0.10.67 Apache-2.0, NumPy BSD-3-Clause, Python PSF, FFmpeg project full build under its bundled licence, installed Google Chrome under its own terms | Local tools only. No software bundled with the MP4 |

The story is fictional. No external samples, music, fonts or reference footage are embedded.
