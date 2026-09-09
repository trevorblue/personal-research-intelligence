# Contributing

## Development Workflow

1. **Pick an issue** from GitHub Issues / Projects
2. **Create a branch** from `main`: `feature/<descriptive-name>`
3. **Implement** the change
4. **Write tests** if applicable
5. **Create a PR** with a clear description of what and why
6. **Get review** from a collaborator
7. **Merge** to `main`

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
