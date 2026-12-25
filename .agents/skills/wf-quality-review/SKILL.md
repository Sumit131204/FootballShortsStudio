---
name: wf-quality-review
description: >-
  Workflow for comprehensive pre-release QA across video specs, A/V sync,
  character consistency, factual accuracy, licensing, and hook retention.
  Trigger via /wf-quality-review or natural language.
---

# Workflow: Quality Review

Use [V3](../../../style-bibles/CREATIVE_DIRECTION_V3.md) over prior examples or presets.

Follow [AGENTS.md](../../../AGENTS.md). Execute sequentially in single-agent mode.

## Creative Direction V3
Route inspected media to Phase C with the eight V3 categories and separate feasibility. Incomplete evidence means no total. Never convert a script subtotal into an export score. Follow the [studio standard](../../../style-bibles/CREATIVE_DIRECTION_V3.md).

## Steps
1. **Technical & Visual QA:** Run [video-quality-reviewer](../video-quality-reviewer/SKILL.md) (`ffprobe`, `volumedetect`, contact sheet frame inspection).
2. **Character Consistency Check:** Run [character-consistency-manager](../character-consistency-manager/SKILL.md) against `identity.json` specs.
3. **Fact & Parody Check:** Run [football-fact-checker](../football-fact-checker/SKILL.md) on script, captions, and `seo.md`.
4. **Copyright & Licence Check:** Run [copyright-and-licence-reviewer](../copyright-and-licence-reviewer/SKILL.md) to ensure `CLEARED` status for all assets.
5. **Hook & Pacing Check:** Confirm [audience-retention-analyst](../audience-retention-analyst/SKILL.md) blockers are resolved and save consolidated `episodes/<slug>/qa_report.md`.

## Directed production

Compare visual and audio observations with validation.json and continuity.json. Report unanswered checks and targeted fixes before final output. Follow the [Phase B contract](../../../docs/PHASE_B.md) for HyperFrames paths and checks. Its shared timeline replaces separate legacy edit and mix handoffs.

## Phase C

For the latest preview or final review use [Phase C](../../../docs/PHASE_C.md). Execute routed fixes in the same agent. Limit ordinary passes to two. Only the controller issues readiness.

## Reference retrieval
Use [football-reference-intelligence](../football-reference-intelligence/SKILL.md) and scripts/reference_guide.py. Run quality. Record PASS or FAIL with a second and evidence for each reference_checks field in V3 review.json. Verify at phone size, mute, listening alone and combined. Keep technical gates independent.
