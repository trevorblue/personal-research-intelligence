# ADR-001: Knowledge Architecture — Three-Layer Storage

## Status

Accepted

## Date

2026-09-09

## Context

The system needs to store research knowledge in a way that supports:

- Semantic search by the AI agent
- Structured queries (provenance, relationships, experiments)
- Human browsing and editing
- Platform independence (no single tool becomes the brain)

## Decision

Use three complementary storage layers:

1. **Vector DB (Qdrant, local)** — Semantic embeddings for similarity search
2. **Structured DB (SQLite initially, PostgreSQL later)** — Metadata, provenance, relationships, experiments, feedback
3. **File-based (Obsidian vault / Markdown)** — Human-readable, wikilinked knowledge graph

A sync pipeline keeps all three in sync: when a note is created or updated, it is embedded and upserted to the vector DB, and its metadata is updated in the structured DB.

## Rationale

- Vector DB alone can't track provenance, temporal knowledge, or structured relationships
- Structured DB alone can't do semantic search
- File-based alone can't do either, but is the only layer humans can comfortably browse and edit
- All three together give the system and the user complementary capabilities

## Consequences

- We must maintain sync between three storage layers
- Schema changes require updating all three
- The knowledge core is the structured DB + vector DB; Obsidian is an interface
- Any future UI (web app, API) reads from the knowledge core, not from Obsidian files

## Alternatives Considered

- **Vector DB only:** Can't track provenance or structured relationships
- **Obsidian only:** Can't do semantic search, makes agent access fragile
- **Graph DB (Neo4j):** Powerful but adds infrastructure complexity too early; revisit if the relationship model outgrows SQLite
