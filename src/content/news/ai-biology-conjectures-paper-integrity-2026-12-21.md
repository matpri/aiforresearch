---
title: "AI biology conjectures, flagged papers and Horizon Europe budget"
description: "This week: Anthropic's AI biology conjectures, AI flags of papers with random-looking data, agent audits and Horizon Europe budget calls."
pubDate: 2026-12-21T14:31:48Z
issue: 6
tags: ["AI for Science", "Research Integrity", "EU Research Funding", "Research Agents", "Claude Code"]
sources: 19
aiGenerated: true
model: "claude-haiku-5-5"
---

This week's issue covers Anthropic's AI biology conjectures, a Nature report on AI-flagged papers, and an audit protocol for AI discovery agents. It also looks at calls for a bigger EU research budget and guidelines for studies that use language models as subjects. Four Claude Code skills close the issue.

## Top stories

### 1. Anthropic releases hundreds of AI biology conjectures

*AI for science* · Nature news · 2026-12-17

Anthropic has released hundreds of AI-generated biology conjectures. Nature describes them as insights backed by computer evidence but not yet confirmed in experiments. The company offers $100 million to scientists who test them.

**Try it in your research:** A molecular biology group could choose one conjecture close to its own project and design a small lab test for it. Read any grant terms carefully before applying, since the summary gives no details.

Source: [Nature news: Anthropic releases hundreds of AI biology ‘conjectures’ — and offers $100 million for testing them](https://www.nature.com/articles/d41586-026-04156-y)

### 2. AI flags hundreds of papers with random-looking data

*Open science & integrity* · Nature news · 2026-12-17

Large-scale literature searches powered by AI have flagged hundreds of papers whose data seem to have been created by random number generators. Nature reports concerns about both research integrity and the methods used to audit studies.

**Try it in your research:** A journal editor or research integrity officer could check whether datasets in their field show the same warning signs before accepting them. A PhD student writing a literature review could check whether any papers they cite have been flagged.

Source: [Nature news: AI flags hundreds of papers with data seemingly created by random number generators](https://www.nature.com/articles/d41586-026-04116-6)

### 3. Audit step catches false claims from discovery agents

*AI for science* · arXiv: AI for scientific discovery · 2026-12-15

Five AI discovery agents found many true candidates in test data, but 18% to 66% of their reported claims were false. The authors propose Audited Discovery, a protocol that separates exploring the data from reporting results.

**Try it in your research:** Before trusting an AI agent's findings, a lab could run the same agent on a synthetic dataset where the true answer is known, as the study did. The lab then sees how many of the agent's claims were wrong.

Source: [arXiv: AI for scientific discovery: Controlling False Discoveries via Auditing Scientific Agents](https://arxiv.org/abs/2612.23740v1)

### 4. OpenAI measures human oversight of AI research agents

*AI for science* · OpenAI · 2026-12-18

OpenAI tracked the decisions Codex made when designing experiments. It also measured how often researchers could identify those decisions.

**Try it in your research:** A lab that lets an AI agent design experiments could log each design choice the agent makes and check how many a researcher catches on review. That gives the team a figure for how closely it is watching the agent.

Source: [OpenAI: Staying in the loop: Measuring human oversight of agent-mediated AI research](https://openai.com/index/human-oversight-of-ai-research)

### 5. CASCADE agents build and reuse their own research skills

*AI for science* · Nature Machine Intelligence · 2026-12-16

Huang et al. present CASCADE, a multi-agent system for scientific research. The system builds and keeps skills through continuous learning and self-reflection. The authors report that it outperforms Claude Code, Codex and OpenClaw on a materials science and chemistry benchmark.

**Try it in your research:** A materials group comparing AI agent tools could use the benchmark described in the paper as a first test before giving any agent its own calculations.

Source: [Nature Machine Intelligence: Cumulative agentic skill creation through autonomous development and evolution](https://www.nature.com/articles/s42256-026-01350-5)

### 6. Research groups ask for a bigger Horizon Europe budget

*EU policy & funding* · Science|Business · 2026-12-16

Almost 40 European research organisations have asked national governments to commit to a bigger EU research budget. Their call came one week after the European Council postponed talks on a long-term spending plan.

**Try it in your research:** A research manager with a Horizon Europe project could ask finance staff to model a smaller budget for the next call. This would show which activities hold up if the funding falls short.

Source: [Science|Business: Research sector renews call for €200B Horizon Europe budget](https://sciencebusiness.net/news/horizon-europe/research-sector-renews-call-eur200b-horizon-europe-budget)

### 7. AI spots flaws that peer reviewers miss, humans still judge

*Open science & integrity* · The Hindu · 2026-12-20

Scientists usually review papers unpaid, alongside their own work, and even minor problems can take much of their time. The Hindu reports that AI spots flaws that peer reviewers miss, yet only humans can size up studies.

**Try it in your research:** A PhD student who reviews for a journal could run a draft through an AI checker before writing their report. They would then judge the study's importance themselves and state in the review which tool they used.

Source: [The Hindu: AI spots flaws peer-reviewers miss, yet only humans can size up studies](https://www.thehindu.com/sci-tech/science/ai-spots-flaws-peer-reviewers-miss-yet-only-humans-can-size-up-studies/article71834992.ece)

### 8. Guidelines for studies that use LLMs as research subjects

*Papers* · Nature Machine Intelligence · 2026-12-16

Ontrup, Aksoy and colleagues propose methodological guidelines for research that uses large language models (LLMs) as research subjects. They adapt standards from behavioural sciences and statistics to improve reproducibility and the quality of conclusions.

**Try it in your research:** A psychology or economics team that runs survey-style tests on a chatbot could use the guidelines to plan and report its tests, so colleagues can repeat them.

Source: [Nature Machine Intelligence: Methodological guidelines for reproducible empirical research with large language models as research subjects](https://www.nature.com/articles/s42256-026-01355-0)

### 9. Neural network decodes quantum errors in real time

*Papers* · Nature Machine Intelligence · 2026-12-21

A neural network decodes quantum errors in parallel, which the authors say makes real-time error correction scalable. They tested it on experimental data from several superconducting quantum processors. It also ran on a single tensor processing unit at code distances up to 25.

**Try it in your research:** A quantum hardware group could compare its own error-correction results with the decoding accuracy and speed reported in the paper.

Source: [Nature Machine Intelligence: Learning parallel decoding for real-time quantum error correction](https://www.nature.com/articles/s42256-026-01337-2)

## Trending Claude Code skills this week

New to skills? Read [what a skill is](/glossary/skill/) and [how plugins differ](/glossary/plugin/).

### morluto/rea

**What it does:** REA lets a coding agent inspect a built app, game or website on your own computer and explain how a feature works. It returns evidence such as functions, module links or network requests, along with the limits of what it examined. You use it through MCP or from a terminal.

**Why it is trending:** The README says REA works from a built program or a recording, and it shows the evidence behind each answer. Its example opens a real program in Hopper for an agent to read (506,370 stars in total).

**Use it in research:** A security or software-studies group could use it to see which network requests a closed app sends, if the group has the right to analyse that app.

Repository: [morluto/rea](https://github.com/morluto/rea)

### DietrichGebert/ponytail

**What it does:** Ponytail is a plugin with a skill that tells the agent to write only the code a task needs. Once installed, the agent's code replies stay short, while validation and security code stay in.

**Why it is trending:** The README compares the agent with and without the skill on 39 benchmark tasks and reports less code, time and cost. It also says the security tasks passed in every run with the skill (217,579 stars in total).

**Use it in research:** A PhD student who uses an agent to write data-cleaning scripts could get shorter scripts that are quicker to check line by line.

Repository: [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)

### erkamyaman/rust-anything

**What it does:** Rust Anything records what a program does, replays the same inputs against a Rust version and shows where the two differ. It is a free command-line tool and runs with or without a coding agent.

**Why it is trending:** The README says it checks a Rust port against the original at every step and supports many languages, including Python, Java and Go. It also measures the most a run could speed up before any porting starts (created on 2026-11-16, 17,824 stars).

**Use it in research:** A lab with an older Python analysis program that runs too slowly could port one function to Rust and confirm the outputs match the original.

Repository: [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything)

### TiElixir/blender-anything

**What it does:** Blender-anything is an agent skill that takes a phone video of a real place and rebuilds it in Blender at real size. It works out the camera path, scales the scene from known objects and labels each object as measured, estimated or guessed.

**Why it is trending:** The README lists clear outputs: a solved camera path, sizes in metres and labels showing how sure each measurement is. It also shows a sample room rebuilt from a phone video (new this month, 1,794 stars).

**Use it in research:** A field archaeology or building-survey team could film a site on a phone and get a scaled 3D model to record it. The labels show which measurements need checking on site.

Repository: [TiElixir/blender-anything](https://github.com/TiElixir/blender-anything)

## Quick hits

- Science named AI transforming mathematics its 2026 Breakthrough of the Year. Large language models dispatched some of the field's grandest problems, leaving mathematicians amazed and concerned. ([Science news](https://www.science.org/content/article/breakthrough-2026))
- Google has introduced EmbeddingGemma for Biomedicine, an embedding model for biomedical work. Embedding models turn text into numbers so software can compare meanings. ([Google AI blog](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/))
- Two new Datasette plugins can search government open data portals and import CSV, TSV and JSON files into a table by pasting a URL. ([Simon Willison](https://simonwillison.net/2026/Dec/18/search-open-data-portals/))
- The UK will fund open datasets, AI models and tools for preclinical drug discovery through a new Mission One award. The prime minister will also convene an advisory council. ([Unite.AI](https://www.unite.ai/uk-unveils-ai-drug-discovery-award-and-council-for-100-day-goal/))
- Caltech has launched a $7.5 million AI Discovery Initiative to fund faculty-led research and give scholars experience in AI-enabled projects. ([Los Angeles Daily News](https://www.dailynews.com/2026/12/16/caltech-launches-7-5m-ai-research-drive-aimed-at-broadened-scope-of-the-scientific-problems-we-tackle/))
- An LSE Impact Blog post argues that AI-use statements fall short because readers cannot see how authors understood and justified their AI use. ([LSE Impact Blog](https://blogs.lse.ac.uk/impactofsocialsciences/2026/12/16/disclosure-is-not-enough-what-an-ai-use-statement-cannot-tell-readers/))

## This week's takeaway

Before you use an AI agent on your data this week, run it once on a dataset where you already know the answer. Log what it decided and check those decisions yourself.
