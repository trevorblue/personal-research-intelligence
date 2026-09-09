# Contributing

> For the full picture of collaborating on this project — including how n8n
> workflows, the vector DB, the Obsidian vault, and local models are shared
> (or deliberately not shared) — see [docs/collaboration.md](docs/collaboration.md).

## Development Workflow

1. **Pick an issue** from GitHub Issues / Projects
2. **Create a branch** from `main`: `feature/<descriptive-name>`
3. **Implement** the change
4. **Write tests** if applicable
5. **Create a PR** with a clear description of what and why
6. **Get review** from a collaborator
7. **Merge** to `main`

Split work **by capability, not by file** — two people should not be editing the
same file. Before starting: `git checkout main && git pull` then branch.

## What goes in git vs what stays local

| In git | Local only (git-ignored) |
|---|---|
| Python code, docs, ADRs | `.env` (real API keys) |
| n8n workflow JSON exports | Vector-DB data (rebuild from seed scripts) |
| `requirements.txt`, `docker-compose.yml`, setup scripts | Obsidian vault / personal notes |
| Obsidian note templates | Ollama models (`ollama pull`) |
| `.env.example` | SQLite/Postgres data, large PDFs/datasets |

Rule: if it is generated from code, commit the code — not the output. If it holds
a secret or personal data, it never enters git.

## n8n workflows

One person owns a workflow at a time: build → export JSON to
`phase-01-n8n/workflows/` → commit → push. The other person imports the JSON to
run it. To change a workflow you don't own, pull latest, import, edit, re-export,
and note it in the PR so the other person re-imports.

## Branch Naming

```
feature/<name>       — new functionality
fix/<name>           — bug fixes
docs/<name>          — documentation updates
experiment/<name>    — standalone experiments
```

## Architecture Decision Records (ADRs)

Every major architectural decision gets documented in `docs/decisions/`:

```
ADR-NNN-short-title.md
```

Format:

- **Status:** Proposed / Accepted / Deprecated / Superseded
- **Date**
- **Context:** Why this decision is needed
- **Decision:** What we decided
- **Rationale:** Why
- **Consequences:** What follows from this decision
- **Alternatives Considered**

## Commit Messages

Use clear, descriptive commit messages:

```
Add arXiv API client with pagination support
Fix PDF parser handling of two-column layouts
Update knowledge model schema to include provenance fields
```

## Code Style

- Python: follow PEP 8
- Use type hints
- Document functions with docstrings
- Keep functions focused and testable

## Environment

- Use `.env` for secrets (never commit secrets)
- Use `requirements.txt` or `pyproject.toml` for dependencies
- Document setup steps in phase README files
