---
name: football-trend-analyst
description: >-
  Identifies emerging football topics, trending players, clubs, rivalries, and
  fan discussions suitable for animated Shorts. Use after news gathering or
  when selecting high-interest topics without fabricating unavailable trend metrics.
---

# Football Trend Analyst

Follow all shared project constraints in [AGENTS.md](../../../AGENTS.md).

## Activation Conditions
- Assessing which current football storylines have strong audience curiosity or meme/emotional traction.
- Filtering raw news briefs into animation-friendly Short themes.

## Required Inputs
- Recent news brief from `research/football-news/` or a list of candidate topics/clubs/players.
- Optional target audience or competition scope.

## Expected Outputs
- A ranked trend summary distinguishing observed discussion spikes from unavailable quantitative trend metrics.

## Execution Procedure
1. Read the latest brief in `research/football-news/` (if present) and run targeted `search_web` queries on fan discussions, viral moments, and upcoming fixtures.
2. Group topics by angle: **Comedy/Meme**, **Emotional/Underdog**, **Rivalry/Drama**, or **Milestone/Record**.
3. Evaluate each topic on recency, global fan recognition, and visualizability in a 20–45s 2D animation.
4. Explicitly label any missing search-volume or platform trend metrics as `Trend Data Unavailable`.
5. Save the structured trend report to `research/football-news/`.

## Relevant Tools
- `read_file` — inspect existing news briefs.
- `search_web` — check current fan discourse, match hype, and viral moments.
- `write_file` — store dated trend notes.

## Quality Checks
- Every trend notes recency and why it translates to 2D visual storytelling.
- No invented Google Trends percentages or social impression counts.

## Failure Handling
- If search results lack quantitative trend volume, rate qualitative traction (`High/Medium/Low` based on cited coverage) and explicitly state `Quantitative trend data unavailable`.

## Skill Dependencies
- Depends on: `football-news-researcher`.
- Feeds into: `viral-opportunity-strategist`, `youtube-shorts-seo-specialist`.

## Football Animation Example
- **Input:** News brief showing intense fan debate over a club's goalkeeper playing as an emergency striker in stoppage time.
- **Output:** Trend entry tagging `Goalkeeper-Turned-Striker` as High Comedy/Drama potential because fans globally recognize the visual gag of gloves in the opponent's penalty box.

## Output File Conventions
- Path: `research/football-news/YYYY-MM-DD_trends_<slug>.md`

## Credit-Saving Instructions
- Reuse recent `research/football-news/` briefs rather than re-querying already verified match facts.
- Limit analysis to the top 5–8 candidate topics.

## Batch opportunity analysis

After verified event intake run `scripts/story_batch.py trends ID` with local Python. Fill research/competitors/ID-opportunities.json for every incident. Rerunning preserves work. Remove obsolete keys after event edits. Link dated evidence by event source ID and competitor cache or direct URL. Distinguish recognition cues from measured interest. Describe meme examples, similar coverage, emotion, comic mechanism, visual device, distinctive angle, inventory constraints and estimated work range with assumptions. Compare likely finish to the editorial window before ranking.

Use breaking for a just-confirmed development, growing or declining only for comparable rising or falling signals across dated checks, established for sustained coverage, saturated for documented repetition of the same angle and evergreen for durable relevance independent of news. Use unknown when unsupported. Shortlist feasible fresh treatments first. Recheck delayed topics. The batch report owns ranking, so skip independent pitch scores and duplicate trend reports.

## Live topic evidence

Apply [freshness and originality](../../../templates/stories/editorial.md#freshness-and-originality) before developing a new batch. Log the search window and time zone, dated URLs, verified change, independent attention signal and expiry. Distinguish editorial potential from measured demand. Recheck on the pitch date. Never choose an incident merely because its cast resembles a reference.
