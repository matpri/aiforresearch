---
term: "Plugin marketplace"
short: "A catalogue of Claude Code plugins, usually a GitHub repository, that you add once and then install plugins from by name."
category: "Extending Claude"
related: ["plugin", "github-repository", "skill", "slash-command"]
tools: ["hire-your-research-assistant", "hire-your-mck"]
updated: 2026-12-20
---

## What it is

A plugin marketplace is a list of [plugins](/glossary/plugin/) and where to download each one. Technically it is a folder or [GitHub repository](/glossary/github-repository/) with a file called `.claude-plugin/marketplace.json`. Anthropic's docs call it "a catalog, not a hosted store": nobody sells anything, and anyone can publish one.

You add a marketplace once, then install plugins from it. In a [Claude Code](/glossary/claude-code/) session, both steps are [slash commands](/glossary/slash-command/):

```
/plugin marketplace add owner/repo
/plugin install plugin-name@marketplace-name
```

Claude Code adds Anthropic's official marketplace the first time you start it in a terminal. Type `/plugin` to browse it.

## An example from research

An example: a colleague tells you about a plugin for checking citations, published in their GitHub repository `labname/research-tools`. You run `/plugin marketplace add labname/research-tools`, then `/plugin install citation-check@research-tools` (the name after `@` is the marketplace's name as given in its file). The plugin's skills are now available in your sessions. When the colleague publishes a fix, you get the update from the same marketplace.

## How it differs from similar things

| | What it is |
|---|---|
| Plugin marketplace | A catalogue you add to Claude Code with `/plugin marketplace add` |
| [Plugin](/glossary/plugin/) | One package listed in a marketplace |
| Claude Marketplace (claude.com/marketplace) | A website where you browse plugins and connectors. It is not something you add with `/plugin marketplace add` |
| GitHub repository | Where a marketplace's files are usually stored |

## Trust

Anthropic groups marketplaces into official, community and third-party ones. A marketplace published by a colleague is third-party. Whatever the source, a plugin can run code with your user rights, so look at what it contains before installing.

## Where you meet it on this site

Each tool page, such as [hire-your-research-assistant](/tools/hire-your-research-assistant/) and [hire-your-mck](/tools/hire-your-mck/), gives the two commands to add its marketplace and install it.
