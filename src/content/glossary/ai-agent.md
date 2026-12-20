---
term: "AI agent"
short: "An AI system that plans steps and carries them out with tools, such as reading files, running code or searching the web, until a task is done."
category: "AI basics"
related: ["large-language-model", "claude-code", "subagent", "ai-co-scientist", "mcp-server"]
updated: 2026-12-20
---

## What it is

An AI agent is a [large language model](/glossary/large-language-model/) given tools and allowed to use them in a loop. It reads your task, decides on a step, runs it, looks at the result and decides the next step. Tools can include reading and writing files, running a script, searching the web, or querying a database through an [MCP server](/glossary/mcp-server/).

[Claude Code](/glossary/claude-code/) is an agent. You describe a task and it reads your project, edits files and runs commands, asking for your permission along the way according to your settings.

## An example from research

An example: a postdoc has a folder of CSV files from weather stations and a half-finished R script. They ask Claude Code to "clean the station data, flag gaps longer than 24 hours and produce one plot per station". The agent reads the files, writes the cleaning code, runs it, sees an error about a date format, fixes it and runs it again. A plain chat model would only suggest code and leave the running to the postdoc.

## How it differs from a chat model

| | Chat with an LLM | AI agent |
|---|---|---|
| Output | Text | Text plus actions: files changed, code run |
| Steps | One answer per message | Many steps towards one goal |
| Checks its own work? | Only if you paste the result back | Can run the code and read the error |
| Risk | Wrong text | Wrong text and wrong actions, so permissions matter |

## Agents inside agents

An agent can hand part of a job to a [subagent](/glossary/subagent/): a separate assistant with its own context, which returns only a summary. Systems such as Google's [AI co-scientist](/glossary/ai-co-scientist/) go further and use several specialised agents that work together.

## Where you meet it on this site

Both tools on the [tools page](/tools/) run inside an agent. [hire-your-research-assistant](/tools/hire-your-research-assistant/) searches, extracts and verifies in several steps without you guiding each one.
