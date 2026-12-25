---
name: football-character-library
description: Resolve character identities, plan reuse before any generation, register variants and preserve approved versions.
---

# football-character-library

## Activation Conditions
Resolve character identities, plan reuse before any generation, register variants and preserve approved versions. Follow [studio rules](../../../AGENTS.md) and [the library guide](../../../docs/CHARACTER_LIBRARY.md).

## Required Inputs
Name or ID, intended use, identity clues, relevant period and actual shot needs.

## Expected Outputs
Traceable decisions, cached evidence, missing fields and the next action. Never assume release or animation permission.

## Execution Procedure
1. Use lookup by name then plan on the required assets. For a board run character_library.py plan on the shot list. Inspect the active master, local files and scene-specific decisions. Run football-character-research for research rows and repeat the plan.
2. Bind approved paths and existing supplied source dependencies. Inspect equivalent variants. Adapt only separate compatible layers. Keep one target per eye pair. Prevent any overlay on occupied artwork. Reuse Phase 1 timing as comparison only. Hold generation until scoped and authorized.
3. Ingest originals and processed items separately as soon as each completes. Run review only after human visual and rights evidence. Log event IDs as generated, failed, adapted or reused. Replan after each change. Archive evidence, retain the original and refresh dashboard. Use a single writer.

## Relevant Tools
Run scripts/character_vault.py with .venv/Scripts/python.exe. Use local approved tools only.

## Quality Checks
Verify identity, hashes, season, view, approval, rights and continuity independently. Preserve old episode paths and one active master per identity.

## Failure Handling
Keep candidates and progress. Never turn a failed lookup, network error or corrupt file into permission to generate. Resolve missing evidence through available authorized routes.

## Skill Dependencies
[Personality](../football-character-personality/SKILL.md) · [Reference intelligence](../football-reference-intelligence/SKILL.md) · [Character generator](../football-character-generator/SKILL.md)

## Football Animation Example
One new jersey can use a new outfit entry while the same compatible replacement head continues to work.

## Output File Conventions
The permanent index lives in assets/characters/character_registry.json. Store dated findings under research/characters using the permanent ID. See the [guide](../../../docs/CHARACTER_LIBRARY.md).

## Credit-Saving Instructions
Run the smallest relevant query first. Never rescan the reference corpus for a cast lookup. Never request a second copy of a valid supplied source.
