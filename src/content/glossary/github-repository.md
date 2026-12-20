---
term: "GitHub repository"
short: "A project folder stored on GitHub with its full history of changes. Skills, plugins and marketplaces are usually shared this way."
category: "Code and sharing"
related: ["github-stars", "open-source-licence", "plugin-marketplace", "skill"]
updated: 2026-12-20
---

## What it is

A repository, or "repo", is a project folder tracked by Git, a program that records every change to every file. GitHub is a website that hosts repositories, so others can read, download and suggest changes to them. A repository's address has two parts, the owner and the name, written as `owner/repo`.

A public repository can be read by anyone. A private one only by the people you invite. Most repositories have a README file that explains what the project does, and many include an [open source licence](/glossary/open-source-licence/) saying how others may reuse it.

## An example from research

An example: a hydrology group publishes the code behind a paper in a public repository, `hydrolab/snowmelt-model`. Reviewers can run the same code. Two years later a student finds a bug, opens an "issue" to report it, and the group fixes it with a dated record of the change.

## How it relates to skills and plugins

Most [skills](/glossary/skill/), [plugins](/glossary/plugin/) and [plugin marketplaces](/glossary/plugin-marketplace/) for Claude Code live in GitHub repositories. When a tool page tells you to run `/plugin marketplace add owner/repo`, the `owner/repo` part is a GitHub repository address.

| | GitHub repository | Plugin marketplace |
|---|---|---|
| What it is | Any project folder on GitHub | A catalogue of Claude Code plugins |
| Contains | Any files | A `marketplace.json` file listing plugins |
| Relationship | Can host a marketplace | Usually stored in a repository |

## Reading a repository before you install

Before installing a plugin, open its repository and check: the README, the licence, the date of the last change, and open issues. The number of [GitHub stars](/glossary/github-stars/) tells you how many people bookmarked it, not whether it works for your case.

## Where you meet it on this site

Each tool on the [tools page](/tools/) links to its repository. The weekly [news digest](/news/) lists trending Claude Code skill repositories.
