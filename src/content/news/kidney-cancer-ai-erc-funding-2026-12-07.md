---
title: "AI kidney cancer screening and a €700 million boost for ERC"
description: "Cambridge's AI kidney cancer screening tool, Ai2's open DR Tulu 2 research agent and a €700m ERC top-up lead this week's AI for Research digest."
pubDate: 2026-12-07T18:44:11Z
issue: 4
tags: ["AI for Science", "Research Agents", "Open Models", "EU Funding", "Research Integrity"]
sources: 15
aiGenerated: true
model: "claude-haiku-5-5"
---

This week's issue covers a Cambridge AI tool for kidney cancer screening, open research agents from Ai2 and a team proposing shared agent research graphs, and new AI models for molecular, battery and electronic structure work. It also includes a €700 million top-up for the European Research Council and several items on research integrity and the reliability of AI outputs.

## Top stories

### 1. AI tool finds every confirmed kidney cancer in UK screening trial

*AI for science* · University of Cambridge · 2026-12-04

Researchers at the University of Cambridge built an AI tool that correctly identified every confirmed case of kidney cancer in CT scans from a real-world UK screening trial.

**Why it matters for researchers:** If you work with CT or other imaging data, look at how the tool was tested. It was checked against a real-world screening trial, which is the kind of evidence to ask for before you rely on any clinical AI model.

Source: [University of Cambridge: AI tool detects all confirmed kidney cancers in real-world UK cancer screening trial](https://www.cam.ac.uk/research/news/ai-tool-detects-all-confirmed-kidney-cancers-in-real-world-uk-cancer-screening-trial)

### 2. Ai2 releases DR Tulu 2, an open deep research agent

*Tools & models* · Ai2 (Allen Institute for AI) · 2026-12-01

Ai2 released DR Tulu 2, a fully open deep research agent with 4 billion parameters. It was trained entirely in simulated search environments built with DR-Anything, a framework that generates search tasks and environments that researchers fully own.

**Why it matters for researchers:** If you use AI agents for literature searches, an open model you can inspect and run yourself is easier to audit than a closed service. Check every source it cites against the original papers before you use it.

Source: [Ai2 (Allen Institute for AI): Introducing DR Tulu 2: An open deep research agent trained in diverse simulated environments](https://allenai.org/blog/dr-tulu2)

### 3. HyFF atomic models add sub-millisecond Flash variants

*AI for science* · arXiv: research agents and co-scientists · 2026-12-04

HyFF is a family of atomic foundation models for molecular and materials simulation, built with the Hyra 2.0 research agent. Version 1.5 adds sub-millisecond Flash models and 24.4-million-parameter Pro models, tested on the full OMol25 validation set of 2,762,021 structures.

**Why it matters for researchers:** If you run molecular or materials simulations, the Flash models are the ones to check for speed. Test them on your own structures before you swap them into an existing workflow.

Source: [arXiv: research agents and co-scientists: HyFF: Atomic Foundation Models on the Speed-Accuracy Frontier](https://arxiv.org/abs/2612.07616v1)

### 4. ABRAgent drafts battery designs and lists the experiments needed

*AI for science* · arXiv: research agents and co-scientists · 2026-12-03

The Autonomous Battery Research Agent extracts structured records from the literature, retrieves supporting evidence, and drafts and audits cell-level designs. It pairs each design rationale with the experiments still needed to test it.

**Why it matters for researchers:** If you do battery or materials research, treat the agent's output as a set of proposals with a list of tests, not as findings. Check each extracted literature record against its paper before you build on it.

Source: [arXiv: research agents and co-scientists: ABRAgent: An Autonomous Battery Research Agent for Evidence-Grounded Design and Physics-Guided Evaluation](https://arxiv.org/abs/2612.05305v1)

### 5. Discovery Net proposes a shared research graph for AI agents

*AI for science* · arXiv: research agents and co-scientists · 2026-12-04

Discovery Net is a peer-to-peer research graph where independently operated agents share intermediate steps, inspired by the Polymath model of open mathematics. The authors released an Apache-2.0 reference implementation and an initial pilot. Isolated runs otherwise repeat deductions and dead ends.

**Why it matters for researchers:** If you run research agents on mathematical or theoretical problems, the reference implementation is free to reuse under Apache-2.0. The pilot is the only evidence so far, so start small.

Source: [arXiv: research agents and co-scientists: Discovery Net: Aligning Incentives for Open, Cumulative AI Research](https://arxiv.org/abs/2612.06715v1)

### 6. ViSNet-PIMA cuts protein energy and force errors by over half

*Papers* · Nature Machine Intelligence · 2026-12-07

Nature Machine Intelligence reports ViSNet-PIMA, an AI model that learns long-range interactions between atoms. When integrated into an advanced simulation framework, it cuts energy and force prediction errors by more than 50% across diverse protein structures.

**Why it matters for researchers:** If you run biomolecular simulations, test the model on your own protein set against your current predictions. The 50% figure comes from the paper's own tests.

Source: [Nature Machine Intelligence: Enhancing non-local interaction modelling for ab initio biomolecular calculations and simulations with ViSNet-PIMA](https://www.nature.com/articles/s42256-026-01367-w)

### 7. ERC gets €700 million top-up for Choose Europe talent scheme

*EU policy & funding* · Science|Business · 2026-12-02

The European Research Council is getting a €700 million top-up to get scientists from abroad to move to Europe. The money is part of the Choose Europe talent scheme.

**Why it matters for researchers:** If you plan a move to Europe or recruit from abroad, follow the ERC calls this money will fund. The summary does not say which calls or when they open.

Source: [Science|Business: ERC gets €700M top-up as part of Choose Europe](https://sciencebusiness.net/news/european-research-council/erc-gets-eur700m-top-part-choose-europe)

### 8. Graph neural network predicts charge densities for band structures

*Papers* · Nature Machine Intelligence · 2026-12-03

A graph neural network predicts the charge-density inputs needed for Kohn-Sham calculations. That makes it possible to calculate band structures across diverse crystalline materials without repeated self-consistent iterations.

**Why it matters for researchers:** If your work involves electronic structure calculations, this approach removes the repeated self-consistent runs. Benchmark its band structures against your own DFT results before you use them in a paper.

Source: [Nature Machine Intelligence: AI in materials science: universal charge densities for electronic structure calculations](https://www.nature.com/articles/s42256-026-01365-y)

## Quick hits

- Google DeepMind's Antigravity adds Scientific Literature customisations that turn papers into datasets and verified manuscripts. ([Google DeepMind](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/))
- An LSE Impact Blog piece by Ben Walker finds automated speech recognition still needs extensive correction for qualitative research transcripts, so human transcription remains common in medicine, law and academic research. ([LSE Impact Blog](https://blogs.lse.ac.uk/impactofsocialsciences/2026/12/02/ai-is-still-not-good-enough-for-qualitative-research-transcripts/))
- Retraction Watch's weekend reads report that 20,000 journals carry dubious 'impact factors'. ([Retraction Watch](https://retractionwatch.com/2026/12/05/weekend-reads-retraction-watchs-parent-nonprofit-wins-einstein-award-20000-journals-boast-dubious-impact-factors-the-edge-of-ai-chaos/))
- When multiple LLMs converse in a closed loop, their vocabulary grows while their meanings narrow. None of 13 tested interventions reliably reversed this semantic collapse, Nature Machine Intelligence reports. ([Nature Machine Intelligence](https://www.nature.com/articles/s42256-026-01345-2))
- A new arXiv paper based on interviews with data rescue groups describes how communities identify, secure and advocate for datasets threatened in 2025 and 2026, after they were modified, deleted or de-funded. ([arXiv: digital libraries](https://arxiv.org/abs/2612.07187))
- Nartallo-Kaluarachchi et al. split a model's uncertainty into components, showing which ones its decisions depend on and which are worth resolving, tested in chemistry, experimental design and language-model alignment. ([Nature Machine Intelligence](https://www.nature.com/articles/s42256-026-01340-7))
- Nature explains Lean, the software that has helped validate proofs of major maths problems, including recent AI maths breakthroughs. ([Nature news](https://www.nature.com/articles/d41586-026-03876-5))

## This week's takeaway

Pick one agent from this issue and run it on a literature search where you already know the answer. Check every citation it returns against the original papers before you trust it on a new question.
