---
term: "Subagent"
short: "A separate Claude assistant with its own context, instructions and tools. The main session hands it a task and gets back only a summary."
category: "Extending Claude"
related: ["ai-agent", "context-window", "skill", "plugin", "hook"]
tools: ["hire-your-research-assistant"]
updated: 2026-12-20
---

## What it is

A subagent is a helper that [Claude Code](/glossary/claude-code/) can hand work to. It runs in its own [context window](/glossary/context-window/), with its own instructions and a set of tools you choose. It starts fresh: it does not see your conversation, only the task it is given. When it finishes, it sends back a short result.

You define a subagent as a Markdown file in `.claude/agents/` (for one project) or `~/.claude/agents/` (for all your projects). The file needs a name and a description; Claude uses the description to decide when to delegate. You can also ask for one by name, for example "use the reviewer subagent on chapter 2". Claude Code includes some built-in ones, such as Explore for searching through files.

## An example from research

An example: a biologist with 300 PDFs asks Claude Code to find every reported growth rate. Reading all of them in the main session would fill its context. Instead, Claude sends batches of papers to subagents. Each reads its batch and returns a short table. The main session merges the tables.

## How it differs from a skill

| | [Skill](/glossary/skill/) | Subagent |
|---|---|---|
| What it is | Instructions | A separate assistant |
| Where it runs | In the main conversation | In its own context |
| Sees your conversation? | Yes | No, only the task it is given |
| Good for | Following a set procedure | Long side jobs, or an independent second opinion |

The "independent" part matters for checking work. A subagent that has not seen how an answer was produced is less likely to repeat the same mistake.

## How it differs from a hook

A [hook](/glossary/hook/) runs automatically at a fixed moment. A subagent runs when Claude, or you, decides to delegate a task.

## Where you meet it on this site

[hire-your-research-assistant](/tools/hire-your-research-assistant/) ships an evidence-verifier subagent inside its [plugin](/glossary/plugin/). It has not seen the research: it receives one row at a time with the source passage around it, and judges whether the passage supports it.
