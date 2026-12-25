# Football Shorts Production Studio

Personal AI-powered production studio for creating original, funny, emotional, and entertaining **2D animated football YouTube Shorts** using Antigravity, reusable AI skills, and free local tools.

> This workspace is **not** a website, SaaS application, frontend dashboard, or backend server. It is a structured local media production workspace.

## Video previews

Each silent loop shows 4.5 seconds of a fictional football parody. Click a preview to open it separately.

| Manchester United’s Christmas Disaster | Both Feet on the Floor | The Never-Ending Race |
| :---: | :---: | :---: |
| [![A Christmas cake and a 17th-place sign greet United](docs/previews/christmas-disaster.gif)](docs/previews/christmas-disaster.gif) | [![A substitute watches the ball from the bench](docs/previews/both-feet.gif)](docs/previews/both-feet.gif) | [![Pelé shoots as the goalkeeper dives](docs/previews/never-ending-race.gif)](docs/previews/never-ending-race.gif) |
| Full cut · 53 seconds | Full cut · 26 seconds | Full cut · 40 seconds |

## Restoring a clone

Git tracks studio scripts, workflow skills, plans, research notes, manifests and selected artwork. Keep a separate backup of the local media library. A fresh clone needs the original audio, reference recordings and any omitted episode artwork before rerendering. Restore those files to the paths in the episode manifests. Local credentials, analytics, dependencies, backups and exported videos also stay outside Git.

## Hardware Environment

- **OS:** Windows
- **GPU:** NVIDIA RTX 3050
- **RAM:** 16 GB

## Target Output

- **Format:** Vertical YouTube Shorts (9:16)
- **Duration:** 20–45 seconds
- **Resolution:** 1080×1920
- **Style:** Original 2D animated football parody stories

## Workspace Structure

```text
FootballShortsStudio/
├── references/
│   ├── videos/          # Local reference video clips
│   └── images/          # Reference screenshots and frames
├── assets/
│   ├── characters/      # Approved reusable character rigs/designs
│   ├── backgrounds/     # Reusable pitch, stadium, locker room, and scene backgrounds
│   ├── props/           # Balls, trophies, cards, whistles, etc.
│   ├── expressions/     # Reusable facial expression sheets/overlays
│   ├── music/           # Royalty-free background music tracks
│   └── sound-effects/   # Crowd noise, kicks, whistles, comedic SFX
├── research/
│   ├── football-news/   # Verified football news notes and sources
│   └── competitors/     # Competitor observations and verified analytics
├── style-bibles/        # Visual style, color palette, typography, and pacing guides
├── animation-presets/   # Reusable motion, camera, and transition presets
├── templates/           # Script, storyboard, and episode templates
├── episodes/            # Per-episode production folders
├── exports/             # Final rendered 1080×1920 Shorts
├── backups/             # Project backups and archived milestones
├── scripts/             # Local helper/automation scripts
├── docs/                # Project documentation and state tracking
└── README.md
```

## Documentation Index

- [Project Goals & Constraints](docs/PROJECT_GOALS.md)
- [Reference Links](docs/REFERENCE_LINKS.md)
- [Production State](docs/PRODUCTION_STATE.md)

## Antigravity Customization Conventions

Based on the installed Antigravity customization system:

- **Workspace skills** live at `.agents/skills/<name>/SKILL.md` (`.agent/`, `_agents/`, and `_agent/` are also recognized at the project root).
- **Workspace rules** live at `GEMINI.md`, `AGENTS.md`, or `.agents/rules/*.md`.
- **Progressive disclosure:** Only skill names and descriptions are loaded by default; full skill instructions load on demand when activated.
- **Workflows:** Legacy workflow files are superseded by skills (`SKILL.md`).
- **Status:** No workspace skills or workflows have been created yet (awaiting approval).
