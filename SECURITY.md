# Security

## Sensitive Data

This repository will eventually contain or interact with:

- Personal research notes and unpublished ideas
- API keys and credentials
- Project plans and code
- Personal preferences and knowledge models

## Rules

1. **Never commit secrets.** API keys, tokens, passwords go in `.env` (which is in `.gitignore`).
2. **Keep the repo private** until explicitly decided otherwise.
3. **Separate read and write permissions** in the agent system.
4. **Agent authority levels** are enforced (see `docs/agent-design.md`).
5. **Review what gets sent to external APIs** — be aware of what context you're sending to LLM providers.

## Reporting

If you discover a security issue (exposed key, leaked data), fix it immediately and notify all collaborators.
