# Exposure, contact and camera

The delivery clock is 30 fps. Set exposures by the thought and movement. Block start, load, directional change, contact, follow-through and settle only where visible. For a tiny read two contrasting drawings can suffice. For a walk compare heel plant, weight acceptance, passing, lift and opposite contact. Follow belt height and ground landmarks. Unlock the back heel after weight moves. Give a carried object a stable grip and separate inertia.

Use local joint rotation where lengths and overlap survive. Redraw foreshortening, changing palm side, face turns and loaded silhouettes. Switch on a clear exposure. Do not dissolve heads. A handoff needs approach, contact, owner switch and release frames. Check both world and screen contact errors and draw a foreground finger mask if needed. A camera move must reveal something a locked frame cannot show. Track the background to distinguish a pan from a moving layer. Check overscan, axis and settle before a read.

## Native production
Use creative_version 3 in animation_plan.json. Existing Phase E acting_beats keep trigger_frame, delay, transition and hold in frames. Add absolute perception and realization, drawing_track pointing at a track with frame_events, and drawing matching its held asset. Reaction starts at trigger_frame + delay. Hold starts after transition. Recovery is the exclusive end of hold, possibly the cut. Optional sync entries use id matching one audio cue, phase (event, perception, realization, reaction, hold or recovery) and signed frame offset. Any changing camera transform needs move_reason. Procedural idle is rejected. scripts/direction.py checks the native plan during solve. Continue to use owners, pose_anchors, layers and contacts for native shots.

## Dry timing compiler
Run .venv/Scripts/python.exe scripts/performance_v3.py INPUT.json to stdout. This is an independent blocking aid. Do not feed this output directly to production.py.
- frames is the positive shot length. nodes maps joint IDs to optional parent, keys and optional drawings as [frame,asset ID] pairs starting at zero. Keys are [frame,[x,y,degrees,scale],outgoing interpolation] starting at zero. Use step, linear or ease. Positions are local to parent. Camera takes the same keys and camera_reason. Output keeps camera separate.
- beats list node, cause, target and six absolute frame indices event through recovery. Recovery here must be in shot. During hold the selected drawing stays fixed. Parent transforms can still move. grips use start inclusive, end exclusive, prop, hand and offset transform. Match the free trajectory at release manually.
- audio takes id and frame or zero-based beat, phase and optional offset. Output contains world transforms, drawing IDs, holding nodes, camera and 48 kHz sample positions. Native keys instead use x,y,scale,angle and incoming curves. Transfer intentions, verify against native contacts, and audit at delivery scale.

No source rig inferred. A compiler cannot judge anatomy, generate missing keys, guarantee eye contact or substitute for visual inspection.
