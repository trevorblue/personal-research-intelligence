# Personal Research Intelligence System

> An autonomous research discovery, knowledge management, and project scaffolding system — built progressively as a learning vehicle.

## What This Is

A persistent AI system that:

- **Researches** — finds, filters, ranks, retrieves, and analyzes research papers and articles
- **Understands** — extracts structured knowledge (claims, methods, results, limitations) with provenance
- **Remembers** — maintains a growing knowledge base that distinguishes facts from claims from hypotheses
- **Discovers** — proactively surfaces relevant research, connections, and knowledge gaps
- **Builds** — connects accumulated knowledge to coding environments for project scaffolding

It is **not** a RAG chatbot, a PDF search tool, or a collection of disconnected AI demos.

## The Four Core Loops

```
┌─────────────┐     ┌─────────────┐     ┌──────────────────┐     ┌─────────────┐
│  RESEARCH   │────▶│  KNOWLEDGE  │────▶│  RECOMMENDATION  │────▶│    BUILD    │
│             │     │             │     │                  │     │             │
│ Discover    │     │ Extract     │     │ Monitor          │     │ Idea        │
│ Search      │     │ Structure   │     │ Compare          │     │ Retrieve    │
│ Retrieve    │     │ Connect     │     │ Detect gaps      │     │ Plan        │
│ Filter      │     │ Verify      │     │ Rank             │     │ Architect   │
│ Read        │     │ Remember    │     │ Notify           │     │ Code        │
│ Analyze     │     │             │     │ Feedback          │     │ Experiment  │
│ Store       │     │             │     │                  │     │ Results     │
└─────────────┘     └─────────────┘     └──────────────────┘     └──────┬──────┘
      ▲                                                                 │
      └─────────────────────────────────────────────────────────────────┘
                            Results become new knowledge
```

## Core Principles

1. **Knowledge ≠ documents** — Documents are evidence. The system reasons over extracted, structured knowledge.
2. **Every important claim has provenance** — Source, section, confidence, extraction date, verification status.
3. **AI knowledge ≠ human-verified knowledge** — Trust pipeline: Unverified → AI Extracted → Cross-checked → Human Verified → Trusted.
4. **The system models YOUR knowledge** — What you know, what you're learning, your interests, questions, ideas.
5. **The system models YOUR gaps** — What important things you probably don't know yet.
6. **Recommendations optimize attention, not volume** — The system knows when NOT to interrupt you.
7. **User feedback improves personalization** — Interactions become training data for better recommendations.
8. **Knowledge changes over time** — Claims can be supported, challenged, revised, or superseded.
9. **Projects and experiments become knowledge** — Decisions, rejected approaches, results all feed back.
10. **Agents have controlled permissions** — Read/suggest/create/modify/run/deploy levels with human approval.
11. **Everything should be evaluatable** — Retrieval quality, answer faithfulness, recommendation utility — measured, not felt.
12. **The core knowledge layer is platform-independent** — Obsidian is one interface, not the brain itself.

## Progressive Build Strategy

This project is built in adaptive phases. Each phase has a learning objective, builds a capability, evaluates it, and then determines whether the next technology is actually justified.

| Phase | Focus | Learning Objective |
|-------|-------|--------------------|
| 0 | Architecture + docs | System design, knowledge modeling |
| 1 | n8n prototype | AI workflows, APIs, RAG basics, visual debugging |
| 2 | Raw Python RAG | RAG from first principles — understand what n8n hid |
| 3 | LangChain/LangGraph | Framework abstractions — after understanding what they abstract |
| 4 | Agent system | Capabilities, tools, state, controlled autonomy |
| 5 | Persistent second brain | Knowledge storage, Obsidian, vector DB, knowledge graph |
| 6 | Proactive recommendations | Recommendation engine, feedback loop, personalization |
| 7 | Build integration | Knowledge → project specs → coding environment |
| 8 | Evaluation + optimization | Scientific measurement of system quality |
| 9 | Fine-tuning research | LoRA/QLoRA — only after evaluation identifies failure modes |
| 10 | Production | API, deployment, monitoring, multi-user |

> **Rule:** We don't adopt the next technology because "we reached that phase." We adopt it because evaluation showed the current approach can't handle the task well enough.

## Repository Structure

```
personal-research-intelligence/
├── docs/                          # All design documentation
│   ├── vision.md                  # What we're building and why
│   ├── architecture.md            # Master system architecture
│   ├── knowledge-model.md         # Knowledge representation design
│   ├── agent-design.md            # Capabilities, tools, state, permissions
│   ├── roadmap.md                 # Adaptive phase roadmap
│   ├── evaluation.md              # Evaluation framework
│   ├── decisions/                 # Architecture Decision Records (ADRs)
│   └── learning/                  # Concept guides per phase
├── phase-01-n8n/                  # n8n prototype
├── phase-02-rag/                  # Raw Python RAG implementation
├── phase-03-agent/                # Agent system (LangChain/LangGraph)
├── phase-04-production/           # Production deployment
├── phase-05-personalization/      # Recommendation + feedback
├── phase-06-finetuning/           # LoRA/QLoRA experiments
├── experiments/                   # Standalone experiments
├── tests/                         # Test suites
└── scripts/                       # Utility scripts
```

## Development Workflow

- **Branching:** `main` is stable. Feature branches: `feature/<name>`, merge via PRs.
- **Issues + Projects:** GitHub Issues for tasks, GitHub Projects for tracking.
- **ADRs:** Every major architectural decision is documented in `docs/decisions/`.
- **Evaluation:** Every major version change is measured, not just "it feels better."

## Cost Strategy

The system is designed to be free or near-free during development:

| Component | Strategy | Cost |
|-----------|----------|------|
| Infrastructure | Self-hosted (n8n, Qdrant, Docker) | $0 |
| Embeddings | Local (Sentence Transformers) | $0 |
| Vector DB | Qdrant local | $0 |
| Knowledge notes | Obsidian (local) | $0 |
| Database | SQLite/PostgreSQL | $0 |
| Local inference | Ollama (lightweight tasks only) | $0 |
| API calls | Model routing — cheap models for simple tasks, strong models for hard reasoning | $0–10/mo |

## Getting Started

See [docs/roadmap.md](docs/roadmap.md) for the current phase and next steps.

## License

MIT — see [LICENSE](LICENSE).
