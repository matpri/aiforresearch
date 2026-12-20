---
term: "Skill"
short: "A folder with a SKILL.md file of instructions, plus optional scripts and reference files, that Claude loads when a task matches or when you call it."
category: "Extending Claude"
related: ["plugin", "slash-command", "claude-md", "subagent", "mcp-server"]
tools: ["hire-your-research-assistant", "hire-your-mck"]
updated: 2026-12-20
---

## What it is

A skill is a written procedure that Claude can pick up when it needs it. It is a folder containing a `SKILL.md` file. The top of that file has a short description of when to use the skill; the rest holds the instructions. The folder can also contain scripts, templates and reference documents.

Claude keeps only the descriptions of your skills in view. When your request matches one, it loads the full instructions and any files it needs. You can also call a skill directly by typing `/` and its name, which makes it a [slash command](/glossary/slash-command/). Skills work in [Claude Code](/glossary/claude-code/), in the [Claude app](/glossary/claude-app/) on paid plans, and through the API. Anthropic published the format as an open standard, Agent Skills.

## An example from research

An example: a lab writes a skill called `qc-sequencing` that describes how to check a new batch of sequencing files, which script to run and how to report failures. A new PhD student types "check the batch from Tuesday" and Claude follows the lab's procedure.

## How it differs from similar terms

| Term | What it is | In one line |
|---|---|---|
| Skill | Instructions and files for one kind of task | Know-how |
| [Plugin](/glossary/plugin/) | A package that can hold skills, subagents, hooks and MCP servers | The box things are shipped in |
| [MCP server](/glossary/mcp-server/) | A program that gives Claude new tools or data | Access |
| [Subagent](/glossary/subagent/) | A separate assistant with its own context | A helper you delegate to |
| [Hook](/glossary/hook/) | A command that runs automatically at a set moment | A rule that always fires |
| [CLAUDE.md](/glossary/claude-md/) | Project rules read every session | Standing orders |

A skill tells Claude how to do something. An MCP server lets it reach something. A plugin is how you install several of these at once.

## Where you meet it on this site

[hire-your-mck](/tools/hire-your-mck/) is a skill for consulting-style slide decks. [hire-your-research-assistant](/tools/hire-your-research-assistant/) is a plugin whose main part is a skill. The weekly [news digest](/news/) lists Claude Code skills trending on GitHub.
