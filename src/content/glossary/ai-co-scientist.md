---
term: "AI co-scientist"
short: "An AI system meant to work alongside researchers by proposing and refining hypotheses. Also the name of a Google research system announced in 2025."
category: "AI basics"
related: ["ai-agent", "subagent", "large-language-model", "hallucination"]
updated: 2026-12-20
---

## What it is

"AI co-scientist" is used in two ways. In general, it means an AI system that takes part in the thinking side of research: reading the literature, proposing hypotheses, suggesting experiments and critiquing ideas. The researcher stays in charge and decides what to test.

It is also the name of a specific system. In February 2025 Google Research described an "AI co-scientist": a multi-agent system built with Gemini 2.0. Given a research goal written in plain language, it aims to produce new hypotheses, a research overview and experimental protocols. A supervisor coordinates several specialised [agents](/glossary/ai-agent/) that generate, review, rank and refine ideas in a loop. Scientists can add their own ideas and give feedback along the way. Google reported tests in drug repurposing for acute myeloid leukaemia, liver fibrosis and antimicrobial resistance, and offered access to research organisations through a Trusted Tester Program. Source: [Google Research blog](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/).

## An example from research

An example of the general idea: an ecologist describes an unexplained decline in an alpine plant population and asks an AI system for candidate explanations. It returns several hypotheses, each with the studies it draws on and an experiment that could rule it out. The ecologist discards the ones that ignore local conditions and designs field work for the rest.

## How it differs from a research assistant tool

| | AI co-scientist | Evidence-collecting tool |
|---|---|---|
| Main output | New hypotheses and study ideas | Facts and figures with sources |
| Main risk | Plausible ideas that are not new or not sound | Wrong or [hallucinated](/glossary/hallucination/) numbers |
| Example | Google's AI co-scientist | [hire-your-research-assistant](/tools/hire-your-research-assistant/) |

## How it relates to subagents

The multi-agent design is the same basic pattern as [subagents](/glossary/subagent/) in Claude Code: separate assistants, each with one job, coordinated by a main one. The difference is scale and purpose, not the principle.
