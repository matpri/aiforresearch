---
term: "Slash command"
short: "A command you type in Claude Code starting with /, such as /init or /plugin. It runs a built-in action or calls a skill by name."
category: "Extending Claude"
related: ["skill", "plugin", "claude-md", "prompt"]
updated: 2026-12-20
---

## What it is

In [Claude Code](/glossary/claude-code/), anything you type that starts with `/` is a slash command. There are two kinds.

- **Built-in commands** run fixed actions in Claude Code itself. Examples: `/help`, `/compact` (shrinks a long conversation), `/init` (drafts a [CLAUDE.md](/glossary/claude-md/) file), `/memory` (opens your memory files), `/plugin` (manages plugins).
- **Skills called by name.** Every [skill](/glossary/skill/) can be started by typing `/` and its name, for example `/qc-sequencing`. Skills from a [plugin](/glossary/plugin/) carry the plugin's name as a prefix, as in `/plugin-name:skill-name`.

Claude Code used to have separate "custom commands", stored as files in `.claude/commands/`. Those have been merged into skills. Old command files still work, but Anthropic recommends writing new ones as skills.

## An example from research

An example: a postdoc opens Claude Code in a new analysis folder and types `/init`. Claude looks through the folder and writes a draft CLAUDE.md describing the scripts and data. The postdoc then types `/plugin` to browse and install a plugin for making figures. Later, they call one of its skills directly with `/figures:journal-style`.

## How it differs from a prompt and a skill

| | [Prompt](/glossary/prompt/) | Slash command | Skill |
|---|---|---|---|
| What you type | Free text | `/` plus a name | Free text or `/name` |
| What happens | Claude decides how to respond | A fixed action, or a named skill starts | Claude follows the skill's instructions |
| Who triggers it | You | You | You, or Claude when your request matches |

The main point: a slash command is a way of starting something. A skill is the procedure that runs. You can start a skill with a slash command, or let Claude start it when your request fits its description.

## Where you meet it on this site

The tool pages, such as [hire-your-research-assistant](/tools/hire-your-research-assistant/), give the `/plugin` commands you need to install each tool.
