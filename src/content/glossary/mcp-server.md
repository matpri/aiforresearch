---
term: "MCP server"
short: "A program that connects Claude to an outside tool or data source, such as a database or a file store, using the open Model Context Protocol."
category: "Extending Claude"
related: ["connector", "skill", "plugin", "api-key", "hallucination"]
updated: 2026-12-20
---

## What it is

MCP stands for Model Context Protocol, an open standard created by Anthropic for connecting AI applications to tools and data. An MCP server is a small program that speaks this protocol. It offers Claude a set of tools, such as "search this database" or "read this document", and Claude can call them when needed.

Some MCP servers run on your own computer. Others are hosted online and you connect to them by URL. In [Claude Code](/glossary/claude-code/) you add one with the `claude mcp add` command and check them with `/mcp`. In the [Claude app](/glossary/claude-app/), the same idea appears as [connectors](/glossary/connector/).

## An example from research

An example: an energy modeller keeps scenario results in a PostgreSQL database. They add an MCP server for that database to Claude Code, using a read-only database account. Now they can ask "compare peak demand in the BASE and HIGH_RES scenarios for 2040" and Claude queries the database directly instead of asking them to export a CSV.

## How it differs from a skill

| | [Skill](/glossary/skill/) | MCP server |
|---|---|---|
| Gives Claude | Instructions: how to do a task | Access: tools and data it could not reach before |
| Made of | A SKILL.md file and optional scripts | A running program |
| Example | "How our lab checks sequencing files" | "Search our reference database" |

The two work well together. An MCP server lets Claude read the literature database; a skill tells it how your group screens abstracts. A [plugin](/glossary/plugin/) can bundle both.

## Things to watch

- An MCP server can act on whatever it is connected to. Give it read-only access where you can.
- Servers that fetch web pages or documents can pass on text written to mislead Claude. Anthropic's docs advise connecting only servers you trust.
- Some servers need a key for the outside service, similar to an [API key](/glossary/api-key/).

Giving Claude real data through MCP reduces [hallucination](/glossary/hallucination/), because it can look things up instead of recalling them.
