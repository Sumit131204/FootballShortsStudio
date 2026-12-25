# Football sound finder

Use [$football-sound-finder](../.agents/skills/football-sound-finder/SKILL.md) for a named effect or to prepare a selected Short before collection. [Listening notebook](../research/reference-intelligence/sound-design/MEMORY.md) · [14 decision profiles](../research/reference-intelligence/sound-design/choices.json) · [Search vocabulary](../research/reference-intelligence/sound-design/families.json) · [Example request](../templates/sound-finder/example.json)

## Search from the project root

Use the returned selected path for an effect that fits the action. The [reusable SFX catalogue](../assets/audio/reusable_sfx.json) covers 26 Mixkit effects for inclusion in finished Shorts under the [Sound Effects Free License](https://mixkit.co/license/modal/sfxFree/). The finder matches the source record and file hash automatically. The collector carries the metadata forward without another licence review. Keep the technical audition and sync check. Music and unmatched recordings retain their own scope.

```powershell
.venv/Scripts/python.exe scripts/sound_finder.py intent
.venv/Scripts/python.exe scripts/sound_finder.py intent reveal
.venv/Scripts/python.exe scripts/sound_finder.py find "soccer ball kick"
.venv/Scripts/python.exe scripts/sound_finder.py find "paper slide" --episode example-only
.venv/Scripts/python.exe scripts/sound_finder.py plan templates/sound-finder/example.json
.venv/Scripts/python.exe scripts/sound_finder.py inventory
```

The finder reads metadata, hashes and WAV headers locally. It does not listen, mix, download, call a synthesis service or update rights. Use a short noun phrase for a single sound. The 28 families expand common actions. Other phrases match catalogue text directly. A borrowed sport or material can give a false match. Audition before choosing. Search results are ordered by evidence, query words and matched descriptions.

## Planning

Use the example as a data format, never a timing preset. For each shot supply a scene, start frame, exclusive end_frame, intent key, sound, role, cause, listener and tail. Frame numbers are absolute at 30 fps. Use lead for the sound carrying attention, support for a quieter layer and quiet for a full intentional mute. Ducking can retain support. Check the shot clock and nested ambience cuts manually. A plan is a shortlist. The collector owns the [audio contract](../scripts/story_assets.py) with asset IDs, scene, start, end, bus and offset.

Pick the intent by the audience's question. Use contact for a physical consequence, reveal for delayed reading, memory for recognition or recurrence when a failed fix returns. Read the full alternatives with intent. Specify music only if the tone or transition depends on it. For an original music request use the Sound skill by default when available and authorized. Respect the existing studio workflow and spending limits. Do not search external sources for protected music. The memory describes musical purpose and broad instrumentation only.

## Rights and gaps

For music scouting, tag each reviewed local music entry with matching intent keys such as memory or chase. A music beat only returns tracks tagged for its purpose. A missing local match leaves an original music brief. For effects, discovery links include [whistles](https://mixkit.co/free-sound-effects/whistle/), [glass](https://mixkit.co/free-sound-effects/glass/), [water](https://mixkit.co/free-sound-effects/splash/), [engines](https://mixkit.co/free-sound-effects/engine/) and [laughter](https://mixkit.co/free-sound-effects/laugh/). These are catalogue leads only.

The catalogue reads effects.json in assets/sound-effects, earlier episode phase_b/effects.json, incoming review files and an optional assets/audio/sound_index.json. New rows should contain path, title, kind (music or effect), heard, tags as a list, source, author, license, terms, duration and sha256. Retain original metadata, evidence date, restrictions, attribution and usage scope. Tag authorized music by broad use and texture only. Keep original audio in approved asset folders. Ignore unknown musical material until reviewed.

- Episode evidence means that the exact bytes match evidence for that episode through [audio_rights.py](../scripts/audio_rights.py). A direct user authorization and an independently verified licence are different claims. Confirm intended use, scope and conflicts before binding.
- Licence review means a source record was found. Check its terms and the exact item before use. Unverified, conflicting or damaged material stays out of the mix. Never infer permission from the words free or copyright in a filename.
- Discovery links identify catalogue pages for effects only. Check each individual item on the day of use. When an effect is missing, search a precise physical description, audition authorized candidates and document findings. Do not obtain competitor samples. For ordinary foley, consider an original local recording. For crowd or commentary use authorized non-identifying material.
- A candidate shorter than the planned window needs editorial review. Never loop a one-shot by default. Distinguish decay after contact from an effect starting late.

## Memory maintenance

The original [listening log](../research/reference-intelligence/sound-design/cues.json) and per-recording sound.csv are study evidence. Rebuild MEMORY.md with the memory command after changing the decision profiles. Keep source mix observations separate from original recommendations. For each pilot or release append a dated listening note to the episode QA report with cue ID, frame, source hash, chosen sound, rejected alternative, what the phone speaker revealed and the change that fixed it. Retain reusable observations under heard and tags in the optional sound_index.json. Recheck scope on every new episode. Never generalize a single reaction into a permanent rule.
