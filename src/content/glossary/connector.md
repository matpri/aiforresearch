---
term: "Connector"
short: "A link between the Claude app and an outside service, such as Google Drive or PubMed, built on MCP, that lets Claude search and read it."
category: "Extending Claude"
related: ["mcp-server", "claude-app", "skill", "hallucination"]
updated: 2026-12-20
---

## What it is

A connector lets the [Claude app](/glossary/claude-app/) reach a service outside the chat. Once you connect, say, your Google Drive, Claude can search and read your documents there when a question needs them. Behind the scenes, a connector is a remote [MCP server](/glossary/mcp-server/): a program hosted online that speaks the Model Context Protocol.

You turn connectors on in the app's settings. Many are listed in a directory, including services relevant to research such as PubMed. You can also add a custom connector by giving the URL of a remote MCP server. On Team and Enterprise plans, an administrator usually adds connectors for the organisation and each member then signs in to their own account.

## An example from research

An example: a clinical researcher enables a PubMed connector and asks Claude "find recent randomised trials on vitamin D and fracture risk in older adults and list them with PMIDs". Claude searches PubMed through the connector and returns records it actually retrieved, which the researcher can open and check. Without the connector, Claude would answer from memory and could [hallucinate](/glossary/hallucination/) citations.

## How it differs from an MCP server

| | Connector | MCP server |
|---|---|---|
| Where you use it | Claude app (web, desktop, mobile) | Claude Code, the Claude app, and other MCP-compatible tools |
| How you add it | Click in settings, sign in | `claude mcp add` in Claude Code, or as a connector in the app |
| Runs where | Hosted online, reached from Anthropic's servers | Online or on your own computer |
| Relationship | A connector is an MCP server presented in the app | The underlying technology |

## How it differs from a skill

A connector gives Claude access to a service. A [skill](/glossary/skill/) gives it instructions. A literature-review skill could tell Claude how to screen papers; a PubMed connector lets it find them. You can use both in the same conversation.

## Where you meet it on this site

New connectors are covered in the weekly [news digest](/news/).
