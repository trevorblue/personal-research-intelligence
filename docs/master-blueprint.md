# Personal Research & Intelligence System — Master Blueprint

> **Status:** Canonical consolidated overview.
> **Role:** This is the single source of truth for *what* the project is and *how* it progresses.
> The other `docs/*.md` files are detailed drill-downs and must not contradict this file.
> If they diverge, this file wins until it is updated.

## How this document relates to the rest of the repo

| Concern | Authoritative file |
|---|---|
| Overview, loops, roadmap, principles | **this file** |
| Problem statement, who it's for | `docs/vision.md` |
| System diagrams, storage, model router, observability | `docs/architecture.md` |
| Knowledge representation, provenance, trust, temporal model | `docs/knowledge-model.md` |
| Capabilities, tools, permissions, when-not-to-act | `docs/agent-design.md` |
| Metrics, evaluation datasets, when to evaluate | `docs/evaluation.md` |
| Phase-by-phase learning objectives and gates | `docs/roadmap.md` |
| Decisions with rationale | `docs/decisions/ADR-*.md` |
| Per-phase concept guides | `docs/learning/*.md` |
| Team workflow, what is shared vs local | `docs/collaboration.md` |

This file supersedes the earlier root-level `personal-research-intelligence-master-blueprint (1).md`, which duplicated the `docs/` tree and should be removed.

---

# 1. Vision

## 1.1 One sentence

A persistent AI system that continuously researches, extracts structured and provenance-aware knowledge, remembers it over time, proactively surfaces high-value discoveries, models what the user knows and does not know, and connects that knowledge layer to coding and building tools.

## 1.2 What it is NOT

- Not a RAG chatbot over PDFs.
- Not a paper-recommendation feed.
- Not a "second brain" that is just a searchable pile of AI summaries.
- Not a framework demo.
- Not an autonomous agent that acts without approval.
- Not an Obsidian automation.
- Not, by default, a multi-agent system.

## 1.3 Core idea

```text
Research → Knowledge → Discovery → Ideas → Build → Results → New Knowledge → Research
```

The system becomes more useful as validated knowledge, user context, research history, project experience, experiments, and feedback accumulate.

## 1.4 Why it exists (from vision.md)

Discovery is manual, reading is slow, storage is chaotic, retrieval is broken, connections are invisible, knowledge gaps are silent, and research is disconnected from building. This system handles the whole lifecycle and learns what matters to the user.

## 1.5 The project is four things at once

1. A real research tool the builders use.
2. A progressive learning project through the full AI/ML stack.
3. A portfolio project.
4. A potential product for research teams.

Every phase is the same product rebuilt with the next technology.

---

# 2. Main Objectives

The system should eventually be able to:

1. Continuously discover relevant research, articles, papers, code, datasets.
2. Search in response to explicit research questions.
3. Read and analyze research material.
4. Explain difficult concepts, math, methods, results, limitations.
5. Compare papers, techniques, models, findings.
6. Extract structured knowledge from sources.
7. Preserve provenance for important claims.
8. Store knowledge persistently as a second brain.
9. Connect new knowledge with existing knowledge.
10. Model the user's interests and existing knowledge.
11. Detect potential knowledge gaps.
12. Proactively recommend useful research and learning material.
13. Distinguish genuinely important discoveries from noise.
14. Generate candidate research questions and project ideas.
15. Support the transition from research to implementation.
16. Connect research context to coding/building environments.
17. Store project decisions, experiments, results, lessons.
18. Feed project outcomes back into the knowledge system.
19. Evaluate itself scientifically, not by vibes.
20. Remain modular enough that individual technologies can be replaced.

---

# 3. The Four Core Loops

## 3.1 Research Loop — reactive

```text
Research question
  → Query planning (decompose into sub-questions)
  → Source search (arXiv, Semantic Scholar, web, RSS, GitHub, ...)
  → Document retrieval
  → Filter / deduplicate
  → Relevance ranking
  → Text extraction
  → Chunking / representation
  → Analysis (methods, claims, results, limitations)
  → Synthesis (compare across papers, find patterns)
  → Answer with citations + provenance
  → Extract useful knowledge
  → Store (if approved)
```

Candidate sources: academic papers, research databases, websites, news, RSS, GitHub, datasets, books, lecture material, technical docs, other user-approved sources. Exact tools chosen per phase.

## 3.2 Knowledge Loop — internal metabolism

```text
Raw source → Document → Evidence → Claims / concepts / methods / results
  → Provenance → Verification → Relationships
  → Connection to existing knowledge → Persistent knowledge
```

Knowledge changes over time:

```text
Paper A supports X (2025)
Paper B challenges X (2026)
Paper C revises X  (2027) → current understanding: X holds under conditions Z only
```

The system needs temporal / versioned knowledge, not a flat "X is true".

## 3.3 Recommendation Loop — proactive

```text
Monitor sources
  → Discover candidates
  → Compare against interests, existing knowledge, projects, questions, gaps
  → Score
  → Decide: notify now / weekly digest / save silently / suppress
  → Deliver with a type label
  → Capture feedback
  → Update personalization
```

Candidate score factors (weights to be **designed and evaluated**, not assumed):
relevance, novelty, importance, user interest, knowledge-gap fit, recency, connection to current projects, potential research value, minus a duplication penalty.

Recommendation type labels (concepts, not fixed requirements):
**New**, **Connection**, **Potential Idea**, **Deep Dive**, **Remember**, **Related**.

**Recommendation is bigger than "what paper should I read?"** It should also answer:
what should I learn, what am I missing, what connects to what I know, what contradicts something I believe, what technique should I try, what could I build, what question do I keep hitting and never resolving, what research direction looks promising.

**Attention management.** The goal is not maximum content shown — it is to optimize the user's attention and learning value. The system must know when *not* to notify. Initial (revisable) exploration mix: 70% core interests / 20% adjacent / 10% unexpected.

## 3.4 Build Loop — knowledge to action

```text
Idea
  → Retrieve relevant accumulated knowledge
  → Research gaps / related work
  → Project specification
  → Architecture → implementation plan
  → Coding environment (Claude Code / IDE agent — a CONSUMER of the knowledge layer)
  → Build → Experiment → Results
  → Lessons / decisions / evidence → Knowledge store
```

A project spec may contain: problem, motivation, requirements, architecture, components, technology choices (with reasoning drawn from the knowledge base and provenance), schema, APIs, agent design, evaluation strategy, roadmap, relevant research, risks, assumptions.

## 3.5 How the loops connect

```text
                    EXTERNAL WORLD (papers / web / code / datasets / RSS)
                               │
                               ▼
                         RESEARCH LOOP
                               │
                               ▼
                    KNOWLEDGE CORE / SECOND BRAIN
                               │
             ┌─────────────────┼─────────────────┐
             ▼                 ▼                 ▼
      Recommendation       User queries        Build
          Loop                                  Loop
             │                 │                 │
             └─────────────────┼─────────────────┘
                               ▼
                 New knowledge, ideas, projects, experiments
                               │
                               └────────────► Knowledge Core
```

---

# 4. Knowledge Architecture

## 4.1 Fundamental principle

**Knowledge ≠ documents.** Documents are evidence. The system reasons over structured representations extracted from them.

## 4.2 Transformation chain

```text
SOURCE → DOCUMENT → EVIDENCE → CLAIM → INTERPRETATION → KNOWLEDGE
  → RELATIONSHIP → INSIGHT / HYPOTHESIS → IDEA → PROJECT
  → EXPERIMENT → RESULT → NEW KNOWLEDGE (feeds back)
```

Conceptual model, not yet a schema. An **experiment is not "just another document"** — it is a first-class node that produces new knowledge (see §6).

## 4.3 First-class entities (candidate)

documents, sources, evidence, claims, concepts, methods, models, results, people, organizations, projects, experiments, decisions, ideas, questions, hypotheses, user interests, user knowledge, knowledge gaps, relationships, feedback, preferences.

## 4.4 Three perspectives must never silently merge

- **What the source says** — the actual claim a paper makes.
- **What the AI thinks** — interpretation, synthesis, inference, explanation.
- **What the user thinks** — the user's own understanding, belief, hypothesis, conclusion.

---

# 5. Knowledge Status, Provenance, Trust

## 5.1 Status tags

`[FACT]` `[CLAIM]` `[INTERPRETATION]` `[HYPOTHESIS]` `[QUESTION]` `[IDEA]` — refined through implementation and evaluation.

## 5.2 Trust pipeline

```text
Unverified → AI Extracted → AI Cross-checked → Human Verified → Trusted
```

Not every item must pass every stage. The point is that the system knows **how much confidence to place** in each item.

## 5.3 Provenance fields

source, document, section, page/table/figure, extraction date, source publication date, confidence, verification state, supporting evidence, conflicting evidence, and whether the statement came from a source, an AI inference, a user interpretation, or an experiment.

Bad: "Use architecture X because it's better."
Good: "Architecture X was selected because Papers A, B, C reported Y under conditions Z."

---

# 6. Experimental Knowledge

The Build Loop produces knowledge that must be captured: why a decision was made, alternatives considered, what was rejected and why, assumptions, implementation, experiment config, dataset/version, metrics, results, failures, lessons, conclusions, open questions.

```text
Research:  Technique X improves accuracy.
Claim:     X improved metric Y under conditions Z.
Interpretation: X might work for our problem.
Idea:      Test X on our dataset.
Experiment: X vs baseline.
Result:    X performs worse (0.73 vs 0.81 F1).
New knowledge: X may not generalize to this domain. (rejected approach, reason recorded)
```

Six months later "why didn't we use X?" has an answer.

---

# 7. Personal Knowledge Model

The system models the **user**, not only external knowledge:

what I know, don't know, am learning, am interested in, have researched, believe, have questioned, am working on (projects), have as ideas, have run (experiments), which explanations worked for me, what I found useful, what I rejected.

Enables: personalized explanation ("you already understand gradient descent, so the only new concept is…"), gap detection, learning-path suggestions, "what should I investigate next?"

---

# 8. Knowledge Gaps

Gap detection is a major feature. Infer candidate gaps from: unanswered questions, repeated failed retrievals, prerequisite relationships, concepts encountered but not understood, topics recurring in research, missing links between known concepts, projects blocked by missing knowledge, user feedback, explicit statements of uncertainty.

Distinguish a **possible** gap from a **confirmed** gap.

---

# 9. Agent Architecture

## 9.1 Principle: capabilities first, agents later

Do **not** create multiple agents because multi-agent is fashionable. Define capabilities, tools, state, permissions, memory, verification, orchestration, evaluation first. Introduce separate agents only when evaluation shows specialization helps.

## 9.2 Capabilities (regardless of implementation)

research planning, search, retrieval, document analysis, extraction, comparison, critique, synthesis, knowledge management, recommendation, explanation, build assistance, evaluation.

## 9.3 Implementation progression

| Phase | Shape |
|---|---|
| 1–2 | Sequential workflow. No agents. Functions calling functions. |
| 3 | Chains with tool use; possibly a single agent with multiple tools. |
| 4 | Stateful graph (LangGraph) — because the workflow genuinely has state, branching, retries, human-approval points. Single agent + tools first. |
| 4+ (only if evaluation justifies) | Multiple specialized agents, e.g. Planner → Researcher(s) → Analyst → Critic → Synthesizer — **or** one reasoning agent + specialized tools + state + verification. Let measurement decide. |

## 9.4 Permission levels

| Level | Actions | Approval |
|---|---|---|
| L1 | Read knowledge, search, retrieve | Automatic |
| L2 | Suggest changes, propose knowledge | Automatic |
| L3 | Create files, write notes | Notify user |
| L4 | Modify existing knowledge, update repo | Require approval |
| L5 | Run commands, execute tests | Require approval |
| L6 | Deploy, publish | Explicit approval |

**The AI proposes; the human decides what becomes trusted knowledge or runs high-risk actions.**

## 9.5 When the agent should NOT act

Do not maximize searches, papers, notifications, tool calls, generated text, or agent activity. Optimize for usefulness, accuracy, relevance, novelty, learning value, research value, attention. Sometimes the correct action is **do nothing**. Decision criteria: relevance threshold, novelty check, importance filter, attention budget, confidence floor.

## 9.6 Retry / fallback

Search → results poor → reformulate query → retry (max 2–3) → still poor → report "insufficient results" honestly. **Never hallucinate sources.**

---

# 10. Model Architecture & Cost Control

## 10.1 A router, not one LLM for everything

```text
REQUEST → TASK CLASSIFIER →  lightweight | normal | hard
                              │             │        │
                         local model    cheap API  strong API
```

| Task | Tier |
|---|---|
| Embeddings | Local |
| Simple classification | Local |
| Simple / repetitive extraction | Local or cheap API |
| Metadata extraction | Cheap API |
| Normal explanation | Mid-tier API |
| Complex synthesis, hard research reasoning | Strong API |
| Dev / testing | Local |

## 10.2 Tiers are provider- and price-agnostic by design

Pick concrete models **per phase** and record the choice in an ADR. Verify current model IDs and pricing at implementation time — they change fast. Do not hard-code today's prices or model names into the architecture.

## 10.3 Local model (Ollama) strategy

A prior experiment found local Ollama models too slow for interactive reasoning. Conclusion is **not** "local models are useless" — it is "do not force a local model to do everything." Use local compute for embeddings, lightweight classification, simple repetitive extraction, local experimentation, and privacy-sensitive processing. Use API models where strong reasoning matters. This is a hybrid architecture.

## 10.4 Cost philosophy

Free or near-free during development and learning. Infrastructure ($0): self-hosted n8n (Community Edition), local Qdrant (Docker), Sentence Transformers, SQLite/PostgreSQL, Obsidian, Ollama, Docker, GitHub, arXiv / Semantic Scholar / Telegram APIs. Money enters mainly at strong-model API calls; the router minimizes those. Measure real cost, don't just estimate.

Legend for component tables: 🟢 free/local · 🟡 optional low cost ($0–5/mo) · 🔴 potentially expensive (monitor).

---

# 11. Storage Architecture

Three complementary layers (see `docs/decisions/ADR-001-knowledge-architecture.md`):

```text
                 ┌── Vector DB (Qdrant, local)     → semantic similarity search
Knowledge Core ──┼── Structured DB (SQLite→Postgres)→ metadata, provenance, relationships, experiments, feedback
                 └── File-based (Obsidian / Markdown)→ human-readable, wikilinked graph
```

Raw documents (PDFs) live on the filesystem / object store as reference material.

**Sync pipeline:** note created/updated in the core → embed → upsert to vector DB → update structured DB.

The knowledge core = structured DB + vector DB. Obsidian and any future web app / API / agents are **interfaces** that read from the core.

Graph representation (concepts, people, papers, methods, projects, dependencies): start relational + JSON; move to a dedicated graph DB only if the relationship model outgrows it (candidate ADR-004).

---

# 12. Obsidian's Role

Obsidian is **a human-facing interface**, not the knowledge system. The architecture must survive replacing it.

```text
                 Knowledge Core
        ┌─────────────┼─────────────┐
     Obsidian      Web app        AI agents / API
```

---

# 13. Evaluation

Non-negotiable and continuous. Without it, every architecture change is vibes. Evaluation practice starts at **Phase 2** and every phase transition is gated by measurement; **Phase 8** makes it systematic (benchmark suite + A/B).

| Dimension | Metrics |
|---|---|
| Retrieval quality | Recall@K, Precision@K, MRR, nDCG |
| RAG answer quality | faithfulness, answer relevance, context relevance, citation correctness, completeness, unsupported-claim rate |
| Agent performance | tool-selection accuracy, unnecessary tool calls, retrieval efficiency, cost per session, latency, task completion, trace quality |
| Research quality | finds the papers a human expert finds; identifies real gaps, contradictions, limitations; claim-extraction accuracy; comparison quality |
| Recommendation quality | precision, novelty, diversity, gap-detection accuracy, engagement (click / save / feedback) |
| Knowledge quality | provenance completeness, temporal accuracy, connection quality, stale-knowledge detection |

**Evaluation dataset:** research questions with expected papers, expected claims, expected answer contents, expected gaps, and known failure cases. Start with 10–20; grow. Add every bad answer you notice.

Target statement form: *"Version N improved retrieval recall by X and reduced unsupported claims by Y"* — never *"it feels better."*

Tools: Phase 1–2 manual + basic Python metrics → Phase 3–4 automated scripts → Phase 5+ RAGAS / custom suite → Phase 8 full pipeline with A/B.

---

# 14. Observability

Every major operation is traceable:

```text
User question → agent decision (which capability, why) → tool used → search query
  → documents retrieved → chunks selected → model call (prompt, model, tokens, cost, latency)
  → reasoning/output → knowledge changes → final answer
```

We must be able to ask: why was a source selected / rejected, why was a recommendation generated, why was an answer produced, what evidence supported it, how much did it cost, how long did it take, where did it fail.

Tooling: Phase 1–4 print/log statements → later OpenTelemetry / Prometheus.

---

# 15. Security & Privacy

Once the core holds personal notes, unpublished ideas, research plans, code, project plans, preferences, and experiments, it is sensitive.

Per-phase decisions: what stays local vs goes to an API, what is logged, retention, read vs write permissions (kept separate), agent authority levels, secrets management, repository access, approval workflows.

**API keys and private research are never committed to Git.** `.env` for secrets; `.env.example` for structure. The repository contains the **system**, not the user's private second brain: do not commit API keys, private notes, the personal research database, private project data, credentials, unpublished sensitive research, or unlicensed private datasets.

---

# 16. Human Approval Layer

```text
Research finds something → AI extracts knowledge → [ Approve / Edit / Reject ] → Permanent knowledge
```

Required for: permanent knowledge, important claims, project decisions, code changes, deployment.

---

# 17. Tool-Agnostic Principle + Tool/Resource Map

**Design the system before selecting tools.** First answer: what happens, what enters, what exits, what state must persist, what knowledge must be stored, what decisions are made, what needs evaluation, what needs human approval. Then choose tools. This stops the architecture being shaped by whichever framework we learn first.

"Possible tool" ≠ "chosen tool":

| Need | Phase 1 choice | Later |
|---|---|---|
| Search | arXiv API | + Semantic Scholar, Google Scholar, web, RSS |
| Text extraction | Simple PDF parser | Robust pipeline (PyMuPDF, marker, …) |
| Embeddings | Sentence Transformers (local) | Evaluate alternatives |
| Vector DB | Qdrant (local Docker) | Qdrant (scaled if needed) |
| Structured DB | SQLite | PostgreSQL |
| Knowledge notes | Markdown files | Obsidian vault + plugins/API |
| LLM (lightweight) | Ollama (small model) | Evaluate per task |
| LLM (reasoning) | Strong API | Model router |
| Orchestration | n8n | Python → LangGraph |
| Notifications | Telegram bot | Multi-channel |
| Evaluation | Manual + basic metrics | Benchmark suite |
| Monitoring | Logs / print | OpenTelemetry / Prometheus |
| Deployment | Local | Docker → cloud (if needed) |

Component cost table:

| Component | Cost | Notes |
|---|---|---|
| GitHub | 🟢 | Private repos + collaborators free |
| n8n self-hosted | 🟢 | Community Edition |
| Qdrant local | 🟢 | Docker |
| Sentence Transformers | 🟢 | Local |
| SQLite | 🟢 | Local |
| Obsidian | 🟢 | Local |
| Ollama | 🟢 | Local, lightweight tasks only |
| Docker | 🟢 | Local |
| arXiv / Semantic Scholar / Telegram APIs | 🟢 | Free / free tier |
| LLM API (cheap models) | 🟡 | ~$1–5/mo with routing |
| LLM API (strong models) | 🔴 | Minimize via routing |
| Cloud hosting | 🔴 | Phase 10 only |

---

# 18. Canonical Roadmap

**Progressive but adaptive.** Each phase: learning objective → build a capability → evaluate it → decide whether the next technology is actually justified.

> **Rule:** we do not adopt the next technology because "we reached that phase." We adopt it because evaluation showed the current approach cannot handle the task well enough.

Per-phase structure to fill in each phase README: *technology → concepts to learn → mini exercise → project implementation → what you should understand afterwards → evaluation criteria → gate to next phase.*

| Phase | Focus | Learning objective |
|---|---|---|
| 0 | Architecture & documentation | System design, knowledge modeling |
| 1 | n8n prototype | AI workflows, APIs, RAG basics, visual debugging |
| 2 | Raw Python RAG | RAG from first principles — understand what n8n hid |
| 3 | Framework integration | LangChain, then LangGraph *if* state/branching/loops justify it |
| 4 | Agent system | Capabilities, tools, state, controlled autonomy; single agent first; multi-agent only if evaluation justifies |
| 5 | Persistent second brain | Knowledge core: structured DB + vector DB + graph + provenance + trust pipeline + personal knowledge model + Obsidian interface |
| 6 | Proactive recommendations | Monitoring, scoring, feedback, personalization, gap detection, attention management, 70/20/10 |
| 7 | Build integration | Knowledge → project spec → coding environment → experiment → results back to knowledge |
| 8 | Evaluation & optimization | Systematic measurement; benchmark suite; A/B |
| 9 | Fine-tuning research (LoRA/QLoRA) | Only after evaluation reveals a specific failure mode AND 500+ examples of desired behavior exist |
| 10 | Production | FastAPI, auth, monitoring, cost tracking, deployment, multi-user |

## 18.1 Phase gates (summary)

- **0→1:** architecture docs reviewed and agreed by all contributors.
- **1→2:** you can articulate exactly what every n8n node does and what code would replace it.
- **2→3:** you can explain every RAG component and each design choice; evaluation metrics established.
- **3→4:** framework version matches or beats raw Python, AND you can name specific limitations that agent capabilities would fix.
- **4→5:** the agent demonstrably improves research quality OR efficiency vs the fixed pipeline.
- **5→6:** working second brain with 50+ papers processed, provenance tracked, connections visible.
- **6→7:** recommendations surface papers you would have missed, without notification overload.
- **7→8:** context handed to the coding environment measurably helps; specs are grounded in stored knowledge with provenance.
- **8→9:** evaluation has isolated a specific failure mode and you have collected examples of the desired behavior.
- **9→10:** fine-tuned model beats base + prompting on that failure mode on held-out data.

## 18.2 Mapping to the earlier root blueprint's numbering

The retired root blueprint used a 0–11 scheme. Mapping onto the canonical 0–10:

| Canonical | Root blueprint §28 |
|---|---|
| 3 Framework integration | 3 Framework Abstraction + 4 Stateful Agent Orchestration |
| 4 Agent system | 4 + 5 Specialized Agent Experimentation |
| 5 Persistent second brain | 6 Persistent Knowledge Core + 7 Human Knowledge Interface |
| 6 Proactive recommendations | 9 |
| 7 Build integration | 10 |
| 8 Evaluation & optimization | 8 |
| 9 Fine-tuning | 11 |
| 10 Production | *(absent in root blueprint — retained here)* |

## 18.3 Directory alignment (open action)

Current directories (`phase-01-n8n`, `phase-02-rag`, `phase-03-agent`, `phase-04-production`, `phase-05-personalization`, `phase-06-finetuning`) do **not** track the 10 canonical phases. Decide one:

- **A.** Rename to ten `phase-NN-*` directories matching the table above, or
- **B.** Keep coarse directories and put a mapping note in each README pointing back to this file.

Until resolved, `docs/roadmap.md` + this file are authoritative over directory names.

---

# 19. GitHub Strategy & Development Method

## 19.1 Repository

Private repo, GitHub Free, collaborators invited, branch protection on `main`. GitHub Issues for tasks, GitHub Projects for tracking, ADRs for decisions, documentation-first. Later decide what (if anything) to open-source (framework, components, docs) while keeping the private knowledge data out.

**Immediate setup (repo is currently local-only, one commit on `main`):** create the private GitHub remote, push `main`, enable Issues + Projects, invite the collaborator, protect `main`.

## 19.2 Workflow

```text
Issue → feature branch → implementation → tests / evaluation → PR → review → merge
```

Branch naming: `feature/<name>`, `fix/<name>`, `docs/<name>`, `experiment/<name>`.

Example epic breakdown (Research ingestion): implement arXiv ingestion · implement PDF extraction · extract metadata · deduplicate papers · ingestion tests.

## 19.3 ADRs

Every major architectural decision → `docs/decisions/ADR-NNN-short-title.md` with Status / Date / Context / Decision / Rationale / Consequences / Alternatives Considered.

| ADR | Topic | Status |
|---|---|---|
| ADR-001-knowledge-architecture | Three-layer storage (vector + structured + file) | Accepted |
| ADR-002 (to write) | Vector database choice | Pending Phase 1–2 |
| ADR-003 (to write) | Model-routing strategy | Pending Phase 2–3 |
| ADR-004 (to write) | Knowledge-graph representation (relational+JSON vs graph DB) | Pending Phase 5 |
| ADR-005 (to write) | Evaluation methodology | Pending Phase 2 / 8 |

## 19.4 Collaboration mechanics — shared vs local

Full detail in `docs/collaboration.md`. Summary:

- **Three kinds of work.** Code & docs → normal git. Platform artifacts (n8n
  workflows, Obsidian vault, vector-DB contents) → shared via export files and
  seed scripts, never raw data. Local infra (Docker, Ollama, `.env`) → each
  person runs their own; the repo only documents what is required.
- **In git:** Python, docs, ADRs, n8n workflow JSON exports, `requirements.txt`,
  `docker-compose.yml`, setup scripts, Obsidian note templates, `.env.example`.
- **Never in git:** `.env`, vector-DB data, the personal Obsidian vault, Ollama
  models, database data, large PDFs/datasets. (`.gitignore` already enforces this.)
- **Rule:** if it is generated from code, commit the code, not the output. If it
  holds a secret or personal data, it never enters git.
- **n8n:** one person owns a workflow at a time — build → export JSON to
  `phase-01-n8n/workflows/` → commit → push; the other imports it to run.
- **Day-to-day:** split work by capability not by file; branch per feature;
  `git pull` `main` before starting; merge via PR with review.
- **Coordination:** GitHub Issues under a per-phase milestone, one issue ↔ one
  branch; a Project board for visual state.
- **Environment parity:** `cp .env.example .env` then `bash scripts/setup.sh`
  (or `docker compose up -d`) gets either person to the same running state.

---

# 20. Core Design Principles

1. Knowledge ≠ documents.
2. Every important claim has provenance.
3. AI-extracted knowledge is not automatically human-verified knowledge.
4. The system models the user's knowledge.
5. The system models knowledge gaps.
6. Recommendations optimize attention, not volume.
7. User feedback improves personalization.
8. Knowledge changes over time.
9. Projects and experiments become knowledge.
10. Agents have controlled permissions.
11. Everything important should be evaluatable.
12. The core knowledge layer is platform-independent.
13. Architecture is designed before tools are selected.
14. Use the simplest architecture that satisfies the demonstrated requirement.
15. Do not add multi-agent complexity without evidence it helps.
16. Do not fine-tune until evaluation reveals a reason to.
17. Human approval remains required for high-risk or trusted-state changes.
18. Attention is a limited resource.
19. The system learns from its own failures.
20. The project itself is an experiment in building research intelligence.

---

# 21. What We Do NOT Do Yet

Do not immediately: build the complete system; choose every technology; create five agents; build a complex knowledge graph; fine-tune; deploy to production; pay for many APIs; build a mobile app; create a huge dataset; automate everything; assume Obsidian is the backend; assume one LLM does everything.

First establish architecture and the learning path.

---

# 22. Immediate Next Steps

```text
1. Adopt this file as canonical; remove the root master-blueprint (1).md.
2. Decide directory alignment (§18.3).
3. Align docs/roadmap.md and README.md phase tables to the canonical 10 phases.
4. Create the private GitHub repo, push main, set up Issues + Projects, invite collaborator.
5. Both collaborators run `bash scripts/setup.sh` (or `docker compose up -d`) and confirm identical local state (Qdrant + n8n).
6. Draft ADR-002 (vector DB) and ADR-005 (evaluation methodology) stubs.
7. Build Phase 1: the smallest useful n8n pipeline (query → arXiv → score/summarize → store → digest).
8. Measure it against a 10-question evaluation set.
9. Use the results to decide what Phase 2 must fix.
```

---

# 23. Consolidated Open Decisions

From all design docs, to be resolved during implementation:

- Structured DB schema.
- Obsidian note template structure and the Obsidian ↔ vector DB ↔ structured DB sync mechanism.
- Embedding model choice and re-embedding strategy when models improve.
- Chunking strategy per document type; handling of figures, tables, equations.
- Knowledge-graph representation: relational + JSON vs standalone graph DB (ADR-004).
- Exact LangGraph state schema (Phase 4).
- Whether multi-agent is needed or single agent + tools suffices (Phase 4+ experiment).
- Human-in-the-loop UX: how approvals are presented and captured.
- Cost budget per research session.
- Handling long-running research (hours/days).
- Concrete model IDs per tier per phase (each recorded in an ADR).
- Directory alignment (§18.3).

---

# 24. Reconciliation Notes (what changed vs the root blueprint)

- **One source of truth.** This file replaces `personal-research-intelligence-master-blueprint (1).md`, which duplicated the `docs/` tree.
- **Roadmap unified.** The root blueprint's 0–11 scheme, the `docs/roadmap.md` / README 0–10 scheme, and the six phase directories disagreed. Canonical scheme is the 10 phases in §18, with the mapping in §18.2.
- **Production retained.** The root blueprint omitted a Production phase; kept as Phase 10.
- **Evaluation ordering.** Kept Evaluation as Phase 8 (systematic) but stated explicitly that evaluation is continuous from Phase 2 and gates every transition.
- **Second brain merged.** The root blueprint split "knowledge core" and "Obsidian interface" into two phases; merged into Phase 5 (Obsidian is an interface, not a phase-worth of work).
- **Agent architecture.** Already capabilities-first in both the root blueprint and `agent-design.md`; kept, with the "multi-agent only if evaluation justifies" rule explicit.
- **Model tiers kept provider- and price-agnostic.** Specific model names and prices are not baked in; choose per phase and record in an ADR.
- **ADR references corrected** to the real filename (`ADR-001-knowledge-architecture`) plus a list of ADRs still to write.
