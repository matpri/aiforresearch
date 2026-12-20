---
term: "API key"
short: "A secret code that lets a program use a service, such as Claude, on your account. Usage made with the key is billed to you, so keep it private."
category: "Claude and Claude Code"
related: ["claude-code", "token", "mcp-server", "github-repository"]
updated: 2026-12-20
---

## What it is

An API is the way one program talks to another. An API key is a long secret string that tells the service which account is making the request. For Claude, you create keys in the Anthropic Console. A program that holds your key can send requests to Claude, and the usage, counted in [tokens](/glossary/token/), is charged to your account.

Treat an API key like a password. Anyone who has it can spend on your account.

## An example from research

An example: a data scientist writes a Python script that sends 2,000 open-text survey answers to Claude, one by one, and stores a category for each. The script reads the key from an environment variable called `ANTHROPIC_API_KEY` instead of having it written into the code. When the script is later shared in a [GitHub repository](/glossary/github-repository/), the key stays on the scientist's laptop.

## How it differs from a subscription login

| | Subscription login | API key |
|---|---|---|
| How you use it | Sign in to the [Claude app](/glossary/claude-app/) or [Claude Code](/glossary/claude-code/) with your account | Paste into a program or set as an environment variable |
| Who it is for | People using Claude directly | Scripts, other software, and some Claude Code setups |
| Billing | Your plan | Pay for what you use |

Claude Code can work with either. On first start it asks you to log in. If `ANTHROPIC_API_KEY` is set and you approve it, Claude Code uses the key instead.

## Common mistakes

- Pasting a key into a script and pushing it to a public repository. Bots scan GitHub for exposed keys. If this happens, delete the key in the Console and create a new one.
- Sharing one key across a whole lab. Separate keys make it easier to see who used what.
- Confusing an Anthropic key with keys for other services. An [MCP server](/glossary/mcp-server/) that connects to, say, a database may need its own key for that database.
