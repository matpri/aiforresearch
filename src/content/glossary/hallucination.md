---
term: "Hallucination"
short: "When an AI model states something false as if it were true, such as a citation that does not exist or a number it made up."
category: "AI basics"
related: ["large-language-model", "prompt", "mcp-server", "subagent"]
tools: ["hire-your-research-assistant"]
updated: 2026-12-20
---

## What it is

A hallucination is a confident answer that is wrong. A [large language model](/glossary/large-language-model/) produces text that fits patterns it has learned. It does not check a source unless it has been given one, so it can invent a paper title, an author list, a DOI or a statistic that looks plausible.

Hallucinations are not lies in the human sense. The model has no internal flag that says "I am unsure here". That is why the check has to come from outside: from you, from a source document, or from a second step that compares the answer against that source.

## An example from research

An example: a PhD student asks a chat model for "five recent papers on glacier mass balance in the Eastern Alps, with DOIs". The list looks perfect. Two of the DOIs lead to unrelated papers and one title cannot be found in any database. The student only notices because they open each link.

## How to reduce it

- Give the model the source material instead of asking it to recall facts. Attach the PDF or connect a database through an [MCP server](/glossary/mcp-server/) or [connector](/glossary/connector/).
- In your [prompt](/glossary/prompt/), ask for the exact quoted passage behind each claim.
- Have a second, independent check. A [subagent](/glossary/subagent/) that sees only the claim and the source, and not the reasoning that produced it, is one way to do this.

## How it differs from an outdated answer

An outdated answer was true once and has since changed, for example a policy target revised after the model's training cutoff. A hallucination was never true. Both need checking, but an outdated answer can be fixed by giving the model current documents.

## Where you meet it on this site

[hire-your-research-assistant](/tools/hire-your-research-assistant/) was built around this problem. Each number in its Excel workbook comes with its source and the quoted passage, and a verifier subagent checks every row a second time.
