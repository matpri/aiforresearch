---
name: "hire-your-mck"
summary: "Turns your research, or just the decision you face, into a consulting-style slide deck with editable charts and an Excel workbook that gives a source for every number."
description: "hire-your-mck is a free Claude skill and plugin that builds consulting-style PowerPoint decks with a source for every number. What it does and how researchers can use it."
seoTitle: "hire-your-mck: free Claude skill for consulting-style decks"
kind: "Claude skill and plugin"
byUs: false
author: "brianlee0113"
authorUrl: "https://github.com/brianlee0113"
repo: "https://github.com/brianlee0113/hire-your-mck"
license: "MIT"
install:
  - "claude plugin install hire-your-mck --marketplace brianlee0113/hire-your-mck"
glossary: ["skill", "plugin", "claude-code", "claude-app", "plugin-marketplace"]
order: 10
updated: 2026-12-20
---

## What it does

You give it a brief, for example the decision a board has to take, and it builds a PowerPoint deck in the style of a strategy consultancy. Every slide has a title that states a conclusion in one sentence. The charts are real PowerPoint charts you can edit. Next to the deck you get an Excel workbook, one sheet per slide, with the source, link and quoted passage for every number.

When it cannot find a number, it does not guess. It asks you, and as a last resort the slide shows a "?" with a note on the data that is missing.

## How it works

The tool works like a consulting team and stops at three checkpoints where you decide:

1. **The brief.** Audience, decision, material and look, as multiple-choice questions.
2. **The storyline.** It proposes the main message, an executive summary and a title for every slide. You approve it before any data work starts.
3. **The gaps.** After the research, it asks you to fill in what it could not source.

It can also take a finished memo or draft deck and rebuild it in this format, keeping your numbers and conclusions.

## How a researcher could use it

These are possible uses, not tested claims:

- **A project review meeting.** Turn the results section of your project report into a ten-slide deck for the funder, with the source of each figure in the workbook.
- **A department strategy question.** "Should our lab invest in a shared GPU cluster or use cloud credits?" as a deck built from public price lists and your own usage files.
- **A grant pitch.** A storyline-only deck ("ghost deck") to test whether the argument of a proposal holds before you write it.

## Where to get it

It is a [skill](/glossary/skill/) that you can install in [Claude Code](/glossary/claude-code/) as a [plugin](/glossary/plugin/), or upload to the [Claude app](/glossary/claude-app/) as a zip file. The install command for Claude Code is in the box on this page. The README on GitHub explains the other options.

## Why it is listed here

[Hire your research assistant](/tools/hire-your-research-assistant/), the tool made by AI for Research, borrows its central idea from hire-your-mck: a receipt for every number and a check before delivery. hire-your-mck applies it to slides, Hire your research assistant applies it to research evidence.

hire-your-mck is made by brianlee0113 and is not affiliated with AI for Research. Its README states that it is not affiliated with McKinsey & Company either. Read its licence and README before you use it.
