# Antigravity Capabilities Matrix

Verified against the installed Antigravity environment and built-in `agy-customizations` guide.

| Feature | Support Type | Notes |
| --- | --- | --- |
| Workspace skills | Native | Discovered at `.agents/skills/<name>/SKILL.md` (also `.agent/`, `_agents/`, `_agent/`). |
| `SKILL.md` files | Native | YAML frontmatter (`name`, `description`) + markdown instructions; loaded progressively on demand. |
| Custom workflows | Replaced by Skills | Legacy workflow files are superseded by `SKILL.md` skills (migration skill `migrate-workflows` is built in). |
| Slash commands | Native (UI) | User-facing shortcuts in chat UI (agent recommends them; user triggers them). |
| Image generation | Native | Available via built-in `image-generator` subagent. |
| Browser automation | Native | Available via built-in `browser` subagent (webview browser). |
| Subagents | Native | Built-in `invoke_subagent`, `define_subagent`, `manage_subagents` (single-agent execution kept as default per project constraints). |
| `/plan` | Native (UI) | Available slash command for step-by-step planning before execution. |
| `/learn` | Native (UI) | Available slash command to persist learned behaviors/corrections. |
| `/grill-me` | Native (UI) | Available slash command for interactive plan alignment. |
| `/swarm` | Tool available / Command unconfirmed | Native `swarm` tool exists; `/swarm` slash command is not listed in the current session's slash command list. |
| `/btw` | Unavailable / Unconfirmed | Not listed in the current session's slash command list. |

## Other Available Slash Commands

- `/goal` — Long-running thorough task execution
- `/compact` — Summarize/compact conversation context
- `/schedule` — Recurring or one-shot scheduled tasks
- `/browser` — Web browsing and web app interaction
