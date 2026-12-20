---
term: "Claude Code"
short: "Anthropic's agent that works inside a folder on your computer: it reads your files, edits them and runs commands to finish a task you describe."
category: "Claude and Claude Code"
related: ["claude-app", "ai-agent", "claude-md", "plugin", "skill"]
tools: ["hire-your-research-assistant", "hire-your-mck"]
updated: 2026-12-20
---

## What it is

Claude Code is an [AI agent](/glossary/ai-agent/) from Anthropic. Anthropic's documentation describes it as a tool that "reads your codebase, edits files, runs commands, and integrates with your development tools". You start it inside a project folder, describe a task in plain words, and it works through the steps, asking for permission before actions your settings do not already allow.

It runs in the terminal, in code editors such as VS Code and JetBrains IDEs, in the Code tab of the Claude desktop app, and in the browser. Despite the name, the folder does not have to contain software. It can hold data, a thesis draft or a set of PDFs.

## An example from research

An example: a PhD student in hydrology keeps discharge data, R scripts and figure files in one folder. They open Claude Code there and ask it to "update all figures to use the 2025 data and the colour scheme in CLAUDE.md". Claude Code finds the scripts, edits them, runs them, checks that the new figures exist, and lists what it changed.

## How it differs from the Claude app

| | [Claude app](/glossary/claude-app/) | Claude Code |
|---|---|---|
| Works on | Chat and attached files | A whole folder or repository |
| Runs code? | Limited | Yes, on your machine or in a cloud session |
| Remembers project rules | Through Projects in the app | Through [CLAUDE.md](/glossary/claude-md/) files read at the start of each session |
| Extended with | [Connectors](/glossary/connector/), skills | [Skills](/glossary/skill/), [plugins](/glossary/plugin/), [subagents](/glossary/subagent/), [hooks](/glossary/hook/), [MCP servers](/glossary/mcp-server/) |

## How you extend it

You can add your own [slash commands](/glossary/slash-command/) and skills, or install a plugin someone else built from a [plugin marketplace](/glossary/plugin-marketplace/). Claude Code needs a Claude subscription or an Anthropic Console account, which can use an [API key](/glossary/api-key/).

## Where you meet it on this site

Both tools on the [tools page](/tools/) install into Claude Code. The weekly [news digest](/news/) lists Claude Code skills that are trending on GitHub.
