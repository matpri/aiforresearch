---
term: "Context window"
short: "The amount of text a language model can see at once, counted in tokens. Your messages, its replies and any files must all fit inside it."
category: "AI basics"
related: ["token", "large-language-model", "subagent", "claude-md"]
updated: 2026-12-20
---

## What it is

The context window is the model's working memory for one conversation. It holds your [prompts](/glossary/prompt/), the model's answers, any files you attach and any instructions loaded in the background. Its size is measured in [tokens](/glossary/token/).

When a conversation grows past the limit, older material has to be dropped or summarised. The model cannot see what is no longer in the window. It also does not remember one conversation in the next unless something carries that knowledge over, such as a [CLAUDE.md](/glossary/claude-md/) file in [Claude Code](/glossary/claude-code/).

## An example from research

An example: an energy modeller spends an afternoon in one long chat, first discussing input data for a regional power system model, then debugging a Python script, then drafting a methods section. By the evening the model gives answers that ignore decisions made at lunchtime. Those early messages have been summarised or pushed out. Starting a fresh conversation for each task, with a short note of the key decisions, works better.

## How it differs from training data

| | Context window | Training data |
|---|---|---|
| What it is | Text the model sees in this conversation | Text the model learned from before release |
| Can you change it? | Yes, by what you paste, attach or load | No |
| Example | The three PDFs you attached today | Papers published before the model's cutoff date |

## Why subagents help

A [subagent](/glossary/subagent/) runs with its own, separate context window. It can read fifty files, keep the long details to itself, and send back only a short summary. Your main conversation stays small and focused. This is one reason plugins such as [hire-your-research-assistant](/tools/hire-your-research-assistant/) use a separate verifier subagent.
