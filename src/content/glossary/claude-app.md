---
term: "Claude app"
short: "Anthropic's chat app for Claude, on the web at claude.ai, on desktop and on mobile. You talk to Claude, attach files and add connectors."
category: "Claude and Claude Code"
related: ["claude-code", "connector", "skill", "large-language-model"]
updated: 2026-12-20
---

## What it is

The Claude app is where most people first use Claude. It runs in the browser at claude.ai, as a desktop app for Windows and macOS, and as a mobile app. You type a [prompt](/glossary/prompt/), attach documents, and read the answer in a chat window.

You can extend it in two main ways. [Connectors](/glossary/connector/) give Claude access to outside services, such as your Google Drive or a literature database. [Skills](/glossary/skill/) give it packaged instructions for a recurring task; on the app, skills are available on paid plans.

## An example from research

An example: a research manager drags a 60-page project report into the Claude app and asks for the five main risks, each with the page it comes from. No installation, no terminal. The answer appears in the chat and the manager copies it into an email.

## How it differs from Claude Code

| | Claude app | [Claude Code](/glossary/claude-code/) |
|---|---|---|
| Where you use it | Browser, desktop or phone chat window | Terminal, code editor, the Code tab of the desktop app, or the web |
| What it works on | Files you attach, services you connect | A folder on your computer or a code repository |
| Typical task | Read, summarise, draft, discuss | Write and run code, edit many files, build outputs like Excel workbooks |
| Extensions | Connectors, skills | Skills, [plugins](/glossary/plugin/), [MCP servers](/glossary/mcp-server/), [hooks](/glossary/hook/), [subagents](/glossary/subagent/) |
| Learning curve | Low | Higher: you need to be comfortable with a project folder |

Both use the same Claude models. The difference is what Claude can reach and do. In the app, it mostly reads and writes text. In Claude Code, it acts on your files.

## Where you meet it on this site

[hire-your-mck](/tools/hire-your-mck/) is built as a skill, the format the Claude app also accepts. [hire-your-research-assistant](/tools/hire-your-research-assistant/) is built as a Claude Code plugin because it runs scripts and a verifier subagent.
