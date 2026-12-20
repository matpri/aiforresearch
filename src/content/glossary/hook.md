---
term: "Hook"
short: "A command or check that Claude Code runs automatically at a set moment, such as after every file edit or at the start of a session."
category: "Extending Claude"
related: ["skill", "subagent", "plugin", "claude-md"]
updated: 2026-12-20
---

## What it is

A hook is an automatic action tied to an event in [Claude Code](/glossary/claude-code/). Anthropic's docs list events such as `SessionStart`, `UserPromptSubmit`, `PreToolUse` (before Claude uses a tool), `PostToolUse` (after it uses one) and `Stop` (when Claude finishes answering). You decide which event to watch and what should happen.

Most hooks run a shell command, such as a script. Hooks can also call a web address, ask a Claude model a yes-or-no question, or start a [subagent](/glossary/subagent/). You set them up in Claude Code's settings files, and a [plugin](/glossary/plugin/) can bring its own. The `/hooks` command shows which hooks are active.

## An example from research

An example: a research software engineer wants every Python file Claude edits to be formatted and checked. They add a `PostToolUse` hook that runs a formatter and a linter whenever Claude writes or edits a file. If the check fails, the hook can report the problem back so Claude fixes it. Nobody has to remember to ask.

## How it differs from a skill and from CLAUDE.md

| | Hook | [Skill](/glossary/skill/) | [CLAUDE.md](/glossary/claude-md/) |
|---|---|---|---|
| Who acts | Claude Code itself, always | Claude, when it decides the skill fits | Claude, reading the instructions |
| Can Claude skip it? | No, it fires on its event | Yes, if it does not see the match | It may overlook an instruction |
| Best for | Rules that must always apply | Know-how for a task | Facts and preferences |

Use CLAUDE.md for "please use metric units". Use a hook for "after every edit, run the tests", where you want a guarantee rather than a request.

## Things to watch

A hook runs with your user permissions, like any script you run yourself. Read what a hook does before you add it, especially one that comes inside a plugin from someone else.
