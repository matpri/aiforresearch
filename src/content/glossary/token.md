---
term: "Token"
short: "The small unit of text a language model reads and writes, often a word or part of a word. Context limits and usage are counted in tokens."
category: "AI basics"
related: ["large-language-model", "context-window", "prompt", "api-key"]
updated: 2026-12-20
---

## What it is

A token is the unit of text a [large language model](/glossary/large-language-model/) works with. Short common words are often one token. Long or rare words, numbers and symbols are split into several. The model reads your [prompt](/glossary/prompt/) as a sequence of tokens and writes its answer one token at a time.

You rarely need to count tokens yourself. They matter because two things are measured in them: how much text fits in the model's [context window](/glossary/context-window/), and how much usage you are billed for when you pay through an [API key](/glossary/api-key/).

## An example from research

An example: a biologist uploads 40 long PDFs to a chat and asks for a table of sample sizes. The model answers for the first papers and then reports that the conversation is too long. The files used up more tokens than the context window holds. Splitting the job into batches of a few papers each solves it.

Tables, chemical formulas and text in languages other than English tend to use more tokens per word than plain English prose. A dense supplementary table can cost more than its page count suggests.

## How it differs from a word or a character

| Unit | Who uses it | Example |
|---|---|---|
| Character | Your text editor | "runoff" is 6 characters |
| Word | You, when you count words in an abstract | "runoff" is 1 word |
| Token | The language model | "runoff" may be 1 or 2 tokens, depending on the model |

Each model family has its own way of splitting text, so the same paragraph can be a different number of tokens in Claude and in another model.

## Where you meet it on this site

Tools such as [hire-your-research-assistant](/tools/hire-your-research-assistant/) read many documents in one job. Knowing that each page costs tokens helps you understand why such tools hand work to [subagents](/glossary/subagent/), each with its own context.
