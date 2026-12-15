---
title: "AlphaFold kinase model and SPECTER3 lead this week's research AI"
description: "This week: an AlphaFold model for kinase activity, SPECTER3 open paper embeddings and an EU R&D scoreboard showing slow industrial growth."
pubDate: 2026-12-15T00:53:46Z
issue: 5
tags: ["AI for Science", "Literature Search", "Research Integrity", "EU Research Funding", "Open Models"]
sources: 16
aiGenerated: true
model: "claude-haiku-5-5"
---

This week's issue covers AI models for cryo-EM, cell signalling and literature search, plus new papers on how LLMs affect research assessment and peer review. It also reports the EU's slow industrial R&D growth and a Datasette feature for cleaning tables. Eight stories and eight quick hits follow.

## Top stories

### 1. OpenAI and Ligo test AI on 100 cryo-EM tasks

*AI for science* · OpenAI · 2026-12-10

OpenAI and Ligo Biosciences built CryoAnalysisBench, a benchmark of 100 cryo-EM tasks, to test AI on molecular structure work. GPT-6.2 Astra matched expert results on some simpler molecular structures.

**Why it matters for researchers:** If you work with cryo-EM data, the benchmark gives you a template for testing a model on your own task types. Check model output against reference structures before you rely on it, since the reported matches cover only simpler structures.

Source: [OpenAI: Reconstructing molecular structures with AI](https://openai.com/index/reconstructing-molecular-structures-with-ai)

### 2. New AlphaFold model predicts kinase activity in cells

*AI for science* · Nature news · 2026-12-10

Nature news reports a new AlphaFold model that predicts the activity of kinase enzymes, which relay signals inside cells. The tool could become a component of a future virtual cell.

**Why it matters for researchers:** If your work touches cell signalling or drug targets, activity predictions can serve as a first screen before wet-lab work. The report presents the model as a possible part of a virtual cell, not a finished system.

Source: [Nature news: New AlphaFold model maps hidden chemical signals in cells](https://www.nature.com/articles/d41586-026-04042-7)

### 3. SPECTER3 releases open embeddings for paper and patent search

*Tools & models* · Ai2 (Allen Institute for AI) · 2026-12-08

SPECTER3 is a family of open embedding models for scientific papers and patents. It comes with SPECTER-Bench for training and evaluating scientific search and patent retrieval systems.

**Why it matters for researchers:** If you run literature searches or build related-work pipelines, the open models let you embed papers yourself and test retrieval on SPECTER-Bench. You do not need a closed search service to try them.

Source: [Ai2 (Allen Institute for AI): SPECTER3: Embeddings for scientific search and patent retrieval](https://allenai.org/blog/specter3)

### 4. NVIDIA uses coding agents to find reusable MIP algorithms

*Tools & models* · NVIDIA Technical Blog · 2026-12-14

NVIDIA's technical blog describes coding agents working with cuOpt to discover reusable algorithms for mixed-integer programming. The process involves testing formulations and tuning solver parameters.

**Why it matters for researchers:** If you solve optimisation models for scheduling, logistics or experimental design, the post shows an agent running the formulation and tuning loop. Test any agent-found method on your own benchmark instances before you adopt it.

Source: [NVIDIA Technical Blog: Discover Reusable MIP Algorithms with Coding Agents and NVIDIA cuOpt](https://developer.nvidia.com/blog/discover-reusable-mip-algorithms-with-coding-agents-and-nvidia-cuopt/)

### 5. ChatGPT scores for papers shift with how findings are phrased

*Papers* · arXiv: digital libraries · 2026-12-14

A study compared mean ChatGPT scores for articles with and without each of 128 common phrases introducing findings. It used abstracts from 98,807 journal articles submitted to the UK Research Excellence Framework. The paper asks whether the scores track research quality or only wording.

**Why it matters for researchers:** If your abstracts feed into research assessment, the wording of a findings sentence may move a model score. Do not tune phrasing for a machine grader, and treat any model score as a noisy signal.

Source: [arXiv: digital libraries: Average ChatGPT research quality scores vary depending on how authors introduce their findings](https://arxiv.org/abs/2612.18441)

### 6. TU/e designs a brain-inspired chip with AI agents

*AI for science* · Science|Business · 2026-12-13

Researchers at Eindhoven University of Technology and its Eindhoven AI Systems Institute designed a complete brain-inspired chip. AI agents worked alongside them at every step on the university's own supercomputer.

**Why it matters for researchers:** If you run an engineering or hardware group, the case shows agents taking part in chip design across every stage, on in-house compute. Ask what the agents did at each stage before you copy the workflow.

Source: [Science|Business: TU/e designs a complete brain-inspired chip with AI agents on its own supercomputer](https://sciencebusiness.net/network-updates/eindhoven-university-technology-tue/tue-designs-complete-brain-inspired-chip-ai)

### 7. EU companies' industrial R&D grows only 1.1% in 2025

*EU policy & funding* · Science|Business · 2026-12-14

EU companies' research and development investment grew by only 1.1% in 2025. That is slower than any other region measured by the EU's Industrial Research and Development Investment Scoreboard.

**Why it matters for researchers:** If your bids rely on industry co-funding, this slow growth is the figure to check before you assume matching funds. The scoreboard is the source to cite.

Source: [Science|Business: EU share of global industrial R&D shrinks in 2025](https://sciencebusiness.net/news/international-news/eu-share-global-industrial-rd-shrinks-2025)

### 8. Bayesian method tunes a particle accelerator from user feedback

*AI for science* · Nature Machine Intelligence · 2026-12-14

Eberle et al. present a Bayesian method that optimises a compact particle accelerator by learning a user's goals directly from feedback. The authors report that it outperforms hand-crafted objectives.

**Why it matters for researchers:** If you tune lab instruments by hand, the paper offers a way to learn the operator's goal instead of relying on a fixed score. Check the reward design, since the authors report reduced reward hacking.

Source: [Nature Machine Intelligence: User-aligned optimization of a compact particle accelerator](https://www.nature.com/articles/s42256-026-01341-6)

## Quick hits

- Trail of Bits reported critical vulnerabilities in the orjson Python JSON library, and the maintainer has not released a patched version. If you parse JSON from untrusted sources with orjson, remove it or switch to the meteorjson fork, and check your dependencies for orjson. ([Simon Willison](https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/))
- A new arXiv paper asks whether research grants can steer scientists into new fields without the usual drop in citation impact, which it calls the pivot penalty. Grant writers proposing a change of field may find the evidence useful. ([arXiv: digital libraries](https://arxiv.org/abs/2612.18059))
- An essay on Boolean search strategies argues that poorly built queries can miss relevant studies or add noise, and that search strategies are often under-reported. If you run a systematic review, report your full query in your methods. ([arXiv: research agents and co-scientists](https://arxiv.org/abs/2612.12576v1))
- Times Higher Education asks where AI leaves peer review, starting with a computer scientist who received three almost identical reviews of one paper. He reported that he had not seen this in 12 years in academia. ([Times Higher Education](https://www.timeshighereducation.com/depth/where-does-ai-leave-peer-review))
- An LSE Impact Blog post suggests researchers ask three questions before using AI for academic writing. It focuses on the disfluent moments when writing is hard. ([LSE Impact Blog](https://blogs.lse.ac.uk/impactofsocialsciences/2026/12/09/thinking-of-using-ai-for-academic-writing-ask-yourself-three-questions-first/))
- Google DeepMind is funding a three-year independent postdoctoral fellowship to build AI tools for cancer research. The fellow will connect fragmented genomics, imaging and laboratory data. ([Unite.AI](https://www.unite.ai/google-deepmind-funds-fellowship-to-build-ai-tools-for-cancer-research/))
- Simon Willison demonstrates an unreleased extract columns feature for Datasette. It provides a UI over sqlite-utils that moves columns from a denormalised table into a separate foreign-key table. ([Simon Willison](https://simonwillison.net/2026/Dec/14/refactoring-tables/))
- A preprint screened more than 26,000 full-text papers from eight fields in the CORE database, covering 2015 to 2025, for passages resembling earlier work. It asks whether the scientific literature is losing originality. ([arXiv: digital libraries](https://arxiv.org/abs/2609.32963))

## This week's takeaway

Run one of your known literature searches through SPECTER3 this week and compare the hits with what you already have. If you write a systematic review, record your full Boolean query in your methods before the next search.
