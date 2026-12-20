---
term: "Prompt"
short: "The instruction or question you type to an AI model. A clear prompt says what you want, from which material, and in what form."
category: "AI basics"
related: ["claude-md", "skill", "slash-command", "context-window"]
updated: 2026-12-20
---

## What it is

A prompt is what you write to the model: a question, a task, or a piece of text with instructions. The model answers based on the prompt and whatever else sits in its [context window](/glossary/context-window/).

Good prompts are specific. They name the material to use, the output you expect and the limits. "Summarise this" gets a generic summary. "List each method in these three papers, with sample size and study area, as a table" gets something you can check.

## An example from research

An example: a research manager wants a one-page note on a funding call. A weak prompt is "explain this call". A stronger one is "Read the attached call text. List the eligibility rules, the deadline and the three evaluation criteria, quoting the sentence each one comes from." The second version asks for quotes, which makes errors and [hallucinations](/glossary/hallucination/) easier to spot.

## How it differs from CLAUDE.md, skills and slash commands

| | Prompt | [CLAUDE.md](/glossary/claude-md/) | [Skill](/glossary/skill/) | [Slash command](/glossary/slash-command/) |
|---|---|---|---|---|
| Who writes it | You, each time | You, once per project | You or someone else, once | Built in, or comes from a skill |
| When it applies | This message | Every session in the project | When the task matches, or when you call it | When you type `/name` |
| Typical content | "Fix the plot in figure 3" | "Use metric units. Data is in /data/raw" | A full procedure for a recurring task | A shortcut to a built-in action or a skill |

If you find yourself pasting the same long prompt again and again, that text belongs in a CLAUDE.md file or a skill.

## Where you meet it on this site

The [tools](/tools/) on this site start from a short prompt, such as "collect the installed capacity of heat pumps in Italy with sources". The skill inside the tool supplies the detailed procedure, so your prompt can stay short.
