# Phase 1 inventory

Baseline is intelligence-before.tar. Hits are lines for review, including prohibitions, technical names and historical fixtures. Changed indicates a byte difference. Analysis helpers were staged before backup. Scope excludes installed dependencies, secrets and episode sources.

## .agents/skills

|File|Disposition|Signal lines|
|---|---|---|
|ai-credit-optimizer/SKILL.md|retained|39|
|audience-retention-analyst/SKILL.md|changed|63|
|camera-and-motion-designer/SKILL.md|changed|4, 24, 27, 29, 41, 42, 46, 54, 61|
|channel-performance-analyst/SKILL.md|retained|47|
|character-consistency-manager/SKILL.md|changed||
|character-rigging-engineer/SKILL.md|changed|55|
|competitor-shorts-analyst/SKILL.md|retained||
|copyright-and-licence-reviewer/SKILL.md|retained|4, 14, 24|
|cover-frame-designer/SKILL.md|retained|26, 35|
|dramatic-football-story-writer/SKILL.md|changed||
|emotional-football-story-writer/SKILL.md|changed|22, 27|
|football-animation-director/SKILL.md|changed|37|
|football-audio-designer/SKILL.md|changed|5, 20, 27|
|football-character-designer/SKILL.md|changed||
|football-character-generator/references/workflow.md|retained|9|
|football-character-generator/SKILL.md|changed|3, 59|
|football-character-personality/SKILL.md|added||
|football-comedy-writer/SKILL.md|changed|62|
|football-fact-checker/SKILL.md|retained|14, 45|
|football-meme-intelligence/SKILL.md|changed||
|football-news-researcher/SKILL.md|retained|49|
|football-production-orchestrator/SKILL.md|changed|49|
|football-reference-intelligence/SKILL.md|added||
|football-story-generator/SKILL.md|changed||
|football-trend-analyst/SKILL.md|retained||
|image-prompt-engineer/SKILL.md|changed||
|reference-video-analyst/SKILL.md|changed|32, 53|
|short-form-video-editor/SKILL.md|changed|5, 13, 30, 31, 41, 63|
|story-asset-collector/SKILL.md|changed||
|storyboard-director/SKILL.md|changed|37|
|video-quality-reviewer/SKILL.md|changed||
|video-rendering-engineer/SKILL.md|retained|42|
|viral-opportunity-strategist/SKILL.md|changed||
|wf-animation-production/SKILL.md|changed||
|wf-audio-and-editing/SKILL.md|changed|4, 16, 18|
|wf-character-creation/SKILL.md|changed||
|wf-competitor-analysis/SKILL.md|retained||
|wf-football-news-research/SKILL.md|retained||
|wf-post-production-learning/SKILL.md|retained||
|wf-quality-review/SKILL.md|changed|21|
|wf-reference-video-analysis/SKILL.md|changed||
|wf-story-generation/SKILL.md|changed||
|wf-storyboard-generation/SKILL.md|changed||
|wf-video-rendering/SKILL.md|retained||
|wf-youtube-seo/SKILL.md|retained||
|youtube-analytics-tracker/SKILL.md|retained|20, 27|
|youtube-shorts-seo-specialist/SKILL.md|retained||

## templates

|File|Disposition|Signal lines|
|---|---|---|
|characters/action.json|retained||
|characters/alignment.json|retained||
|characters/animation.json|retained|137|
|characters/appearance.json|retained||
|characters/expression.json|retained||
|characters/identity.json|retained||
|characters/prompts.md|changed|13|
|characters/scene.json|retained||
|footytoons-studio.csv|retained||
|stories/acting.json|retained||
|stories/collection.md|retained|9, 10, 42, 49|
|stories/creative.md|changed|9|
|stories/editorial.md|changed||
|stories/report.md|retained||

## scripts

|File|Disposition|Signal lines|
|---|---|---|
|analyze_reference_videos.py|retained||
|audio_rights.py|retained||
|audit_v3.py|changed|5|
|channel.py|retained||
|character_library.py|changed||
|collection.ps1|retained||
|creative.py|changed|72, 79, 138, 139, 141|
|direct_preview.py|retained||
|direction.py|changed|39, 69, 113, 138, 139, 284, 285|
|football_memes.py|changed||
|footytoons.py|retained||
|learning.py|retained||
|monitoring.py|retained||
|performance_v3.py|changed||
|phase_b_sources.py|retained||
|phase_b_testshot.py|retained|5, 6, 7, 17, 42, 47, 63, 69|
|production.py|retained|58, 61, 64, 67|
|quality.py|changed|10, 235|
|reference_closeups.py|added||
|reference_faces.py|added||
|reference_guide.py|added|55|
|reference_index.py|added|4|
|reference_publish.py|added||
|reference_v3.py|changed|3, 7|
|sprite_tracks.py|retained||
|story_assets.py|changed|221, 369|
|story_batch.py|changed|107, 108, 112, 115, 135, 148, 165|
|studio_mix.py|retained|7, 50|
|test_acting_alignment.py|retained||
|test_creative.py|changed|35|
|test_monitoring.py|retained||
|test_phase_c.py|retained||
|test_phase_e.py|retained|48, 49|
|test_production.py|retained|68, 83|
|test_reference_first.py|retained|20, 21, 30, 40|
|test_reference_intelligence.py|added||
|test_refinement.py|retained||
|test_story_assets.py|retained|90, 107, 114, 118, 119|
|test_v3.py|retained||
|v3_sheets.py|retained||
|validate_studio_architecture.py|changed|358, 386|
|youtube_read.py|retained|100, 131|

## animation-presets

|File|Disposition|Signal lines|
|---|---|---|
|actions.json|outside baseline||
|penalty_motion.py|outside baseline|43, 45|

## style-bibles

|File|Disposition|Signal lines|
|---|---|---|
|ANIMATION_DIRECTION_V3.md|retained|8|
|ANIMATION_STYLE_GUIDE.md|historical defaults|5, 17, 23, 31, 33, 34|
|AUDIENCE_RETENTION_GUIDE.md|historical defaults|5|
|AUDIO_AND_EDITING_GUIDE.md|historical defaults|8, 15, 16, 17, 18|
|BACKGROUND_DESIGN_GUIDE.md|historical defaults|3, 19, 23, 29|
|CAMERA_AND_COMPOSITION_GUIDE.md|historical defaults|5, 12, 13, 25, 26|
|CHARACTER_ACTING_V3.md|retained||
|CHARACTER_CONSISTENCY_GUIDE.md|historical defaults||
|CHARACTER_DESIGN_GUIDE.md|historical defaults|5, 13, 19, 31|
|CHARACTER_DESIGN_V3.md|retained|3|
|COMEDY_PLAYBOOK.md|historical defaults|12|
|COMEDY_STORYTELLING_V3.md|retained|9|
|CREATIVE_DIRECTION_V2.md|historical defaults|3, 5, 13, 25, 64, 83|
|CREATIVE_DIRECTION_V3.md|changed|9|
|CREATIVE_PATTERNS.md|historical defaults|35, 43, 51|
|EMOTIONAL_STORYTELLING_PLAYBOOK.md|historical defaults|13, 20|
|FACIAL_EXPRESSION_GUIDE.md|historical defaults|5, 20|
|FOOTBALL_MEME_GUIDE.md|retained||
|PHASE_E.md|historical defaults|5, 28, 34, 36, 73|
|PRODUCTION_QUALITY_CHECKLIST.md|historical defaults|19, 23, 26|
|REFERENCE_ANALYSIS_V2.md|historical defaults|3, 9, 13, 14, 15, 16, 18, 20, 22|
|REFERENCE_ANALYSIS_V3.md|changed|23|
|SOUND_DIRECTION_V3.md|retained|13, 24, 32, 35|
|STORYTELLING_PLAYBOOK.md|historical defaults|5, 16|
|STYLE_BIBLE.md|retained|3|
|STYLE_CONFIG.json|retained|39|
|TECHNICAL_PIPELINE.md|historical defaults|5, 7, 17, 20, 28, 34|

