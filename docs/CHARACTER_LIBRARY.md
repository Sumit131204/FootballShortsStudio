# FootyToons character library
Phase 2 · 25 December 2026 · infrastructure and synthetic validation only

## Open the studio cast

Double-click [OpenLibrary.cmd](../tools/character-library/OpenLibrary.cmd) in Explorer. It uses the existing studio interpreter to check hashes, refresh the local data snapshot, and open [index.html](../tools/character-library/index.html) in the default browser. The HTML also opens directly with its neighboring browser.js and registry.js. No server, package installation, login or network access is needed. External sources open only when selected. The dashboard is read-only. Use a single writer for updates.

Search by name, alternate spelling, shorthand or permanent ID. Filter by club, nationality, approval, expression or version. Select a card, then Compare masters to see multiple versions together. All files restores components, outfits and motion records. Metadata shows hashes, attribution and compatibility. Research & source references shows available local evidence and external source links. Episode references indicate manifest dependencies and registered uses. Missing items reflect declared gaps and the most recent saved episode plan. A new plan may change them. Refresh after moving or restoring files.

## Starting inventory

[Permanent ID table](../assets/characters/CHARACTER_REGISTRY.md) · [Canonical JSON](../assets/characters/character_registry.json) · [Historic manifest](../assets/characters/asset_manifest.json) · [Research evidence](../research/reference-intelligence/REPORT.md)

Fifteen historical design entries resolve to thirteen identities. The three Ronaldo records share one permanent ID. Saka adds a fourteenth, research-only identity. The 222 historical files include 14 masters, 49 expression images, 73 pose images, 25 other artwork/component files, 60 JSON files and one comparison sheet. Metadata JSON includes rig and inventory records. It does not imply 60 usable animations. Six source entries are tracked separately. The two Welbeck and João Pedro identity records document three supplied internal-production references. Original photography clearance for publication remains separate. Three further entries are study-only. All imported designs are LEGACY regardless of earlier approval status. No V3 master has been approved.

A person is identified by a stable ft_ UUID. The person directory holds character_profile.json and asset_manifest.json. Original paths remain intact. New files are stored under versions/<version>/<category>/<sha256>.<extension> on demand. The main registry is authoritative and written by atomic replacement. Individual manifests, research projections, Markdown and dashboard data are rebuildable. A crash after copying but before recording can leave a complete unindexed file. Retry the same ingest, then run dashboard. No background scanner or generation watcher runs. Do not rerun character_inventory.py on an initialized workspace.

## Commands from the project root

```powershell
.venv/Scripts/python.exe scripts/character_vault.py lookup "CR7"
.venv/Scripts/python.exe scripts/character_vault.py research "Bukayo Saka" --period 2026-27 --club "Arsenal FC" --fields identity,appearance,anatomy --web
.venv/Scripts/python.exe scripts/character_vault.py research "Lionel Messi" --period 2025/26 --fields identity,appearance,anatomy,kit --still
.venv/Scripts/python.exe scripts/character_vault.py plan tools/character-library/example.json
.venv/Scripts/python.exe scripts/character_vault.py audit
.venv/Scripts/python.exe scripts/character_vault.py dashboard
```

For standalone illustrations use `research --still` and set `"animation": false` on each standalone plan request. Research otherwise assumes animation. The flag affects only the local animation source check. It leaves research, rights, provider safeguards and episode checks unchanged.

[Example input](../tools/character-library/example.json) · [Actual dry report](../tools/character-library/example-report.json). The fixture requests no artwork. No live generation ran.

|Lookup|Decision at intake|
|---|---|
|CR7, June 2018, doubtful sideways glance|RESEARCH_REQUIRED for period appearance and anatomy. Retain historical sources. Three old designs are unavailable for automatic V3 reuse.|
|Saka, identity and anatomy only|SOURCE_REFERENCE_REQUIRED for animation. Both research fields hit.|
|Saka, include season appearance|RESEARCH_REQUIRED for appearance alone. The portrait is undated.|
|Welbz, 2026–27|RESEARCH_REQUIRED for appearance and anatomy. The stored user reference passed its hash and period checks.|
|Nico Flint|CREATE_NEW_CHARACTER refers to the first V3 design for this existing fictional identity. This is a planning outcome only.|

## Browser research and identity

[Research skill](../.agents/skills/football-character-research/SKILL.md) · [Library skill](../.agents/skills/football-character-library/SKILL.md) · [Example record](../tools/character-library/smoke.json)

Run research first. The command searches local identities and dated evidence, returns Phase 1 context and produces only missing-field queries. For a new person include identity, appearance, anatomy, personality, gestures, celebrations and memes, plus kit when relevant. In an agent session the research skill executes those queries with authorized Chrome when available. Use --web to select the web-search fallback when the Chrome connection is unavailable. The Python command alone does not control Chrome, browse in the background or infer findings from snippets. Browser availability is checked by the agent. A pending query is not completed research.

Resolve the full name, nationality, position, club, incident, season, birth date and age at the event against official evidence. Use supported aliases only. For namesakes provide distinct_identity_evidence and birth_date. Use person_id to target an established person. Review conflicts before changing records. Never infer citizenship from a club. Unknown qualities remain explicit gaps.

Inspect available front, both three-quarter views, side, smile, surprise, anger, celebration, standing, gait and gesture images. Record the inspected view and capture period, then forehead and hairline, head outline, asymmetry, cheek, jaw, chin, ear, lids, pupil spacing and gaze, brow slope, nose bridge and tip, lips, smile, teeth, dimples, hair and facial hair, neck reach, shoulders, relative height, silhouette, hands, stride and posture. Separate visible observations from proposed exaggeration and from documented interviews, incidents, celebrations, rivalries and supporter jokes. Reuse [Phase 1 craft](../research/reference-intelligence/CRAFT.md) and [personality profiles](../research/reference-intelligence/characters/profiles.json). Use football_memes.py for dated factual and supporter records. A celebrity roster hit does not verify a gesture.

Use record with a workspace JSON file matching the example. It creates the permanent ID automatically. Partial updates append dated observations, retain history and refresh only submitted fields. Each field needs finding, checked, confidence and sources with https URL, publication date or explicit undated status and context. Include period and club/number for kit. Preserve event dates separately in findings or context. Use low confidence for unresolved evidence. Explicit historical records with an exact period can remain usable. Default refresh horizons, in days, are identity and anatomy 365, appearance, kit and memes 30, personality and gestures 180, celebrations 90. These are configurable studio choices in character_vault.py. Refresh sooner when contrary evidence appears. Media remains URL-only unless use is permitted.

### Limited live check

Chrome was absent from the connected browser list. The available in-app browser and public web search opened [England Football's profile](https://www.englandfootball.com/england/mens-senior-team/squad/bukayo-saka) and [the 6 July 2024 Switzerland interview](https://www.englandfootball.com/articles/2024/Jul/06/bukayo-saka-reaction-euro-2024-england-switzerland-20240607). Inspected a tilted near-front portrait and a dated action view. Cached findings and URLs only. The official portrait lacks a verified capture date. No full multiview likeness, supporter meme, signature celebration or animation permission was inferred. A second request for identity, anatomy and appearance queried only appearance. No unrelated browser tabs, user accounts or credentials were accessed.

## Registration and reuse

Use scripts/character_vault.py followed by the command and path to a workspace JSON record. All examples below are data shapes, never authorization to create assets.

1. **record** creates or updates a dossier. For an original fictional role give name and fictional true. Do not identify public figures as fictional.
2. **ingest** stores each completed item immediately, including untouched originals before processing. Supply name or ID, kind, version, path, label, author, license and provenance. Store incoming files within assets, references or episodes. Processed artwork must be lossless RGBA PNG with visible and transparent pixels. Original and reference formats have separate checks. Use kind reference only with documented user_supplied true, provenance, period and authorization of study or animation. Use period any only for explicitly unrestricted period evidence. The supplied file never becomes licensed artwork by this route.
3. **review** references the immutable asset id, name, sha256, reviewer, evidence, status, visual_review and rights_checked. Require actual evidence and both checks true for V3_APPROVED. V3_CANDIDATE, NEEDS_REVISION and DEPRECATED are unavailable for direct reuse. Only an approved master activates its version. Re-review a prior approved master by ID to switch back. Historical records stay read-only. An updated approved drawing needs a fresh version. Preserve originals, earlier files and episode references.
4. **plan** takes requests as in the sample. Supply period, intended animation use, version and relevant compatibility traits. Use animation false only for standalone stills. REUSE_EXISTING is the only direct-use decision. ADAPT_EXISTING requires a new reviewed variant. VISUAL_REVIEW_REQUIRED covers uncertain equivalents, occupied sockets, damaged files, pending reviews and version conflicts. GENERATE_MISSING_VARIANT targets the missing state only. CREATE_NEW_CHARACTER requests one initial master per person. RESEARCH_REQUIRED and SOURCE_REFERENCE_REQUIRED must be resolved separately. Inspect the files even on a match.
5. **event** logs an observed reused, adapted, generated or failed event using a unique event_id, episode, name, event, and asset_id for successes. Include measured seconds and credits only when known. Log each provider attempt once. Historical events never imply a credit saving. Generation calls and credits remain null without evidence. The planner counts compatible requests as potential reuse. The collector separately records approved bindings and measured collection time. The duplicate-prevention count is a planning count of exact reuses plus collapsed generation requests, not a provider billing claim.

### Facial and motion contracts

Use master, head, expression, eyes, eyebrows, nose, mouth, neck, hairstyle, body, hand, leg, pose, gesture, celebration, outfit, accessory, animation, motion, sound, original, contact_sheet or reference as kind. Name outfits and accessories by function and provide club, period, costume, number, rig and editable where applicable. Mark baked_outfit on inseparable drawings. Separate heads from kits. Do not treat an unmarked composite as a detachable face.

Use face_mode complete, modular or none. Expression label carries emotion. Store intensity, view, head_angle, gaze, eyelids, mouth, eyebrows, neck, posture and transition. Include rig/layout where applicable. The initial 31 states come from [the contextual library](../research/reference-intelligence/expressions/library.json). Additional labels are added on ingest. A modular master must declare layout and empty_sockets. A component needs matching layout and cleared_socket. Use occupied and base_face when evaluating a composed view. Declare scene and frame so duplicate socket ownership can be detected. Double-check occlusion and facial duplication visually. For doubtful sideways glance, inspect a compatible suspicious expression before providing equivalence_review. Do not reuse a different gaze.

For motion JSON include fps 30, frames, sorted frame-first keyframes, anchors, joints, easing, anticipation, overshoot, follow_through, delay, hold, recovery, replacements, contacts, sync markers with frame, optional Phase 1 study and scope general or signature. A shared general motion needs a rig ID and retargeting review. Signature motion stays with its owner. Use schedule on a JSON array of id, event, delay, transition, hold, recovery and study per actor. It returns independent boundaries and studied comparison windows. Existing HyperFrames direction and contact checks remain authoritative.

### Production wiring and tests

character_library.py plan retrieves the shot's actions, expressions and optional library_requests. Use asset_traits keyed by state and bindings for non-default job IDs. story_assets.py writes character_reuse.json on live collection, checks approved file paths and supplied references, and blocks unresolved or incompatible jobs. Update the board and bindings to the approved paths and run collection again. File review and use-specific rights evidence remain required. The registered research and design layers are separate.

New Python modules are character_vault.py, character_inventory.py, character_reuse.py and test_character_vault.py. Updated character_library.py, story_assets.py and validate_studio_architecture.py. Updated the generator and its workflow, designer, personality, consistency, rigging, reference intelligence, collector, animation director, story generator, orchestrator, character creation, animation production and storyboard generation skills. The two new skills above own distinct responsibilities.

[Studio tests](../tools/character-library/tests.log) · [Architecture](../tools/character-library/architecture.log) · [Dashboard logic](../tools/character-library/browser-tests.log). Tests use synthetic swatches and JSON in temporary directories. The browser security policy disallowed direct file navigation in the inspection tool. The offline JS test verifies card rendering logic, filters, alias resolution, links and comparison with a minimal DOM fixture. Visual layout and the Windows double-click launch remain unverified. No image-generation service, episode render or paid tool was used.

Backup [phase2-before.tar](../backups/phase2-before.tar), SHA-256 74BA49B81C6FABD792C290A3827FECE3BE083E9D1A33FC024F95EAA00F6AA672, covers the prior scripts, rules, skills, affected docs, character templates, historical index, Markdown registry and research cache. Extract into a separate review directory to compare. Do not overwrite approved artwork, analytics, credentials or historical episode data. New permanent records live alongside the original assets.

Stop after Phase 2. The next separately scoped test is one controlled V3 character design and expression comparison under a still brief. No pending episode has been resumed.
