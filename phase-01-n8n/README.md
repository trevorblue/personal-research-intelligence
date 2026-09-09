# Phase 1 — n8n Prototype

> Status: Not started

## Objective

Build a working research pipeline in n8n as a laboratory — see every step visually before coding anything.

## Pipeline

```
Trigger (manual / schedule)
  → Search arXiv API for research topics
  → Collect and deduplicate results
  → For each paper: call LLM to summarize + score relevance
  → Extract metadata (title, authors, abstract, methods, key claims)
  → Store summaries + metadata (simple storage — JSON / SQLite)
  → Embed summaries → store in Qdrant
  → Send digest notification (Telegram / email)
```

## Setup

1. Self-host n8n via Docker (see `docs/learning/01-n8n.md`)
2. Set up Qdrant locally via Docker
3. Configure API keys in n8n credentials

## What This Phase Teaches

- API integration (arXiv, LLM APIs)
- Prompt engineering for structured extraction
- Embeddings and vector search basics
- Workflow orchestration
- What you'll need to replace when n8n is removed

## Done When

- [ ] End-to-end pipeline works for a research query
- [ ] Results are stored and searchable
- [ ] Digest notification is delivered
- [ ] You can explain what every n8n node does and what code would replace it
