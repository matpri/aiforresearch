---
term: "Large language model (LLM)"
short: "A program trained on huge amounts of text that predicts the next piece of text, which lets it write, summarise, translate and answer questions."
category: "AI basics"
related: ["token", "context-window", "hallucination", "ai-agent", "prompt"]
updated: 2026-12-20
---

## What it is

A large language model, or LLM, is a program trained on a very large collection of text. It learns which words tend to follow which, and uses that to produce new text one small piece at a time. Those pieces are called [tokens](/glossary/token/). Claude, GPT and Gemini are all built on LLMs.

An LLM does not look facts up in a database. It generates text that fits the patterns it learned, so it can sound sure of itself and still be wrong. That failure has a name: [hallucination](/glossary/hallucination/).

## An example from research

An example: a PhD student in hydrology pastes the abstract of a paper on snowmelt runoff into a chat and asks for a plain-language summary for a project report. The LLM rewrites it in a few seconds. The student still checks the summary against the paper, because the model may drop a caveat or round a number differently.

## How it differs from an AI agent

| | LLM | [AI agent](/glossary/ai-agent/) |
|---|---|---|
| What it does | Reads text in, writes text out | Uses an LLM to plan steps and act on them |
| Can it run code or open files? | Not by itself | Yes, through the tools it is given |
| Example | Answering one question in a chat | [Claude Code](/glossary/claude-code/) editing your scripts and running them |

The LLM is the engine. An agent is the engine plus tools and a loop that lets it check its own results and try again.

## What limits it

What you type is the [prompt](/glossary/prompt/). Everything the model can see at once, including your prompt, earlier messages and attached files, has to fit inside its [context window](/glossary/context-window/). Text outside that window does not exist for the model.

## Where you meet it on this site

Every tool on the [tools page](/tools/) runs on Claude, Anthropic's LLM. The weekly [news digest](/news/) covers new models as they come out.
