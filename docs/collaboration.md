# Team Collaboration

> How two people build this project together on GitHub when not everything is
> plain Python — n8n workflows, Qdrant data, an Obsidian vault, Ollama models,
> and API keys all need their own strategy.

## The core problem

The project has three kinds of work, and only the first travels through git normally:

1. **Code & docs** — normal git workflow, no issues.
2. **Platform-dependent artifacts** — n8n workflows, Obsidian vaults, vector-DB
   contents. Shared through **export files and seed scripts**, never as raw data.
3. **Local infrastructure** — Docker containers, Ollama models, `.env` secrets.
   Each person runs their own; the repo only documents what is required.

## What goes in git vs what stays local

| Thing | In git? | How it is shared |
|---|---|---|
| Python code | ✅ | Normal push / pull |
| Docs & ADRs | ✅ | Normal push / pull |
| n8n workflows (JSON exports) | ✅ | Export → commit → import (see below) |
| `requirements.txt` / `pyproject.toml` | ✅ | Pin dependencies |
| `docker-compose.yml` / setup scripts | ✅ | Reproducible environments |
| Obsidian note **templates** | ✅ | Shared templates; personal vaults stay local |
| `.env.example` | ✅ | Template only — no real keys |
| `.env` (real keys) | ❌ | Each person keeps their own |
| Vector-DB data | ❌ | Rebuilt from seed scripts |
| Obsidian vault (personal notes) | ❌ | Personal, local only |
| Ollama models | ❌ | Each person `ollama pull`s them |
| SQLite / Postgres data | ❌ | Rebuilt from migrations / seeds |
| Large PDFs / datasets | ❌ | Download scripts, or git-lfs if truly needed |

`.gitignore` already blocks `.env`, `qdrant_storage/`, `n8n_data/`,
`obsidian_vault/`, `knowledge_vault/`, `data/`, `*.pdf`, `*.db`, and model
binaries. Keep it that way.

## Component-by-component

### n8n workflows

n8n exports each workflow as a single JSON file, which **is** version-controllable:

```
n8n UI → open workflow → menu → Download
→ save to phase-01-n8n/workflows/<name>.json → commit → push
```

Limitations: workflow JSON does not diff meaningfully, and two people cannot
edit the same workflow at once. Treat workflows like design files:

- **One person owns a workflow at a time.** They build/modify it, export, commit, push.
- The other person **imports** the JSON into their local n8n to run it.
- To change a workflow you don't own: pull latest, import, edit, re-export, push,
  and say so in the PR / issue so the other person re-imports.

### Qdrant / vector DB

Never commit vector data — it is large and environment-specific. Commit the
**scripts that build it**:

```
scripts/
├── setup_qdrant.sh     # start Qdrant in Docker
├── seed_vectors.py     # embed + upsert documents  (Phase 2+)
└── reset_vectors.py    # wipe and rebuild          (Phase 2+)
```

Anyone clones the repo, runs the scripts, and reaches the same DB state because
it is **reproducible from code**, not shipped as a blob.

### Obsidian vault

The vault holds personal knowledge and does **not** go in the shared repo. What
goes in the repo is the machinery around it:

```
phase-05-second-brain/
├── templates/            # shared note templates
│   ├── paper.md
│   ├── experiment.md
│   └── claim.md
├── obsidian_writer.py    # generates notes
└── sync_pipeline.py      # syncs notes → vector DB + structured DB
```

Each person points the code at their own local vault path (via `.env`).

### Ollama / local models

Not in git. Document the requirement instead — in `.env.example` or a setup doc:

```
# Local models required:
#   ollama pull mistral:7b
#   ollama pull nomic-embed-text
```

### Secrets

`.env.example` is committed as the template. Each person copies it to `.env` and
fills in their own keys. `.env` is git-ignored and must stay that way.

## Day-to-day workflow

### 1. Split work by capability, not by file

Never both edit the same file. Divide along capability boundaries, e.g. Phase 2:

```
Person A                     Person B
├── ingestion/               ├── retrieval/
│   ├── arxiv.py             │   ├── vector_store.py
│   ├── pdf_parser.py        │   ├── retriever.py
│   └── cleaner.py           │   └── reranker.py
```

### 2. Branch per feature

```
main  (stable, always works)
 ├── feature/arxiv-ingestion     ← A
 ├── feature/pdf-parser          ← A
 ├── feature/vector-retrieval    ← B
 └── feature/reranker            ← B
```

### 3. PR to merge

```
finish work on branch → git push origin feature/<name>
→ open Pull Request → other person reviews / approves → merge to main
→ other person: git checkout main && git pull
```

### 4. Stay in sync — before starting any work

```bash
git checkout main
git pull origin main
git checkout -b feature/my-new-thing
```

## GitHub Issues + Projects for coordination

Track tasks as Issues under a milestone so work is not duplicated. Example:

```
MILESTONE: Phase 1 — n8n Prototype
  #1  arXiv API search node          → A
  #2  LLM summarization node         → B
  #3  Qdrant storage node            → A
  #4  Telegram notification node     → B
  #5  Connect full pipeline          → A + B
  #6  Test with 3 research queries   → A + B
```

Each issue links to a branch; merging the branch closes the issue. Use a GitHub
Project board (Todo / In progress / Review / Done) for the visual state.

## Environment parity

One setup path gets either person from zero to running:

```bash
git clone <repo> && cd personal-research-intelligence
cp .env.example .env          # then fill in keys
bash scripts/setup.sh         # venv + deps + Qdrant + n8n
```

Or, once `docker-compose.yml` is in place:

```bash
docker compose up -d          # brings up Qdrant + n8n
```

Both are committed to the repo so the environments cannot drift.

## Rules of thumb

- If it is generated from code, commit the code, not the output.
- If it contains a secret or personal data, it never enters git.
- One owner per n8n workflow at a time.
- `main` always works; everything else happens on a branch behind a PR.
- An architectural change to how sharing works gets an ADR.
