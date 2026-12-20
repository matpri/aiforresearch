---
term: "Plugin"
short: "A package for Claude Code that installs skills, subagents, hooks and MCP servers together in one step, usually from a plugin marketplace."
category: "Extending Claude"
related: ["skill", "plugin-marketplace", "subagent", "hook", "mcp-server"]
tools: ["hire-your-research-assistant", "hire-your-mck"]
updated: 2026-12-20
---

## What it is

A plugin is a folder that bundles several add-ons for [Claude Code](/glossary/claude-code/) so they install and load as one unit. It can contain [skills](/glossary/skill/), [subagents](/glossary/subagent/), [hooks](/glossary/hook/) and [MCP servers](/glossary/mcp-server/). A small file called `plugin.json` gives the plugin its name and version.

Most plugins come from a [plugin marketplace](/glossary/plugin-marketplace/), which is a catalogue of plugins, often a GitHub repository. Skills from a plugin are called with the plugin's name as a prefix, for example `/my-plugin:review`.

Anthropic's docs point out that an enabled plugin is part of every session. The names and descriptions of its skills and agents take a little room in the [context window](/glossary/context-window/) even when you do not use them, and whatever it runs, it runs with your permissions. Install plugins from sources you trust, and disable those you no longer use with `/plugin`.

## An example from research

An example: a research group wants every member to have the same literature workflow. One person packs a "screen abstracts" skill, a subagent that double-checks inclusion decisions, and an MCP server for the group's reference database into one plugin. Colleagues install it with one command and get all three parts.

## How it differs from a skill

| | Skill | Plugin |
|---|---|---|
| Contains | Instructions and files for one task | Any mix of skills, subagents, hooks, MCP servers |
| Works on its own? | Yes | It is only a container |
| Installed by | Copying a folder, or through a plugin | `/plugin install name@marketplace` |
| Updates | Manual | From the marketplace |

You do not need a plugin to use a skill. A plugin helps when you want to share several parts together, or get updates.

## Where you meet it on this site

[hire-your-research-assistant](/tools/hire-your-research-assistant/) is a plugin: a skill that collects evidence and a verifier subagent that checks each row. [hire-your-mck](/tools/hire-your-mck/) is also distributed as a plugin.
