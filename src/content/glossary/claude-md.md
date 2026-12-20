---
term: "CLAUDE.md"
short: "A plain text file of standing instructions that Claude Code reads at the start of every session, so you do not repeat project rules each time."
category: "Claude and Claude Code"
related: ["claude-code", "prompt", "skill", "context-window"]
updated: 2026-12-20
---

## What it is

CLAUDE.md is a Markdown file you write for [Claude Code](/glossary/claude-code/). Claude reads it at the start of every session and treats it as standing instructions. A project's file sits in the project folder (`./CLAUDE.md` or `./.claude/CLAUDE.md`) and can be shared with colleagues. A personal one at `~/.claude/CLAUDE.md` applies to all your projects.

Typical content: where the data lives, which units and file names to use, how to run the analysis, and what not to touch. Running the `/init` [slash command](/glossary/slash-command/) creates a first draft by looking at your folder. You can open and edit the files with `/memory`.

## An example from research

An example: an energy modelling group keeps this in its project's CLAUDE.md:

```markdown
- Input data is in data/raw. Never edit it.
- Energy in GWh, capacity in MW.
- Scenario names: BASE, HIGH_RES, LOW_DEMAND.
- Run the model with: python run_model.py --scenario NAME
```

Every group member who opens Claude Code in that folder gets the same rules without typing them.

## How it differs from a prompt and a skill

| | [Prompt](/glossary/prompt/) | CLAUDE.md | [Skill](/glossary/skill/) |
|---|---|---|---|
| Loaded | Only in the message you send | Every session, in full | Only when the task matches or you call it |
| Best for | The task at hand | Short facts and rules about this project | A long procedure for a recurring task |
| Cost | Small | Always takes space in the [context window](/glossary/context-window/) | Only its short description is loaded until used |

Anthropic's docs suggest moving a section of CLAUDE.md into a skill once it grows "into a procedure rather than a fact". Keep CLAUDE.md short.

## Not to be confused with auto memory

Claude Code can also keep its own notes between sessions, called auto memory. You write CLAUDE.md; Claude writes auto memory. Both are plain files you can read and edit.
