<div align="center">

# 🧠 Personal Research Intelligence System

**A persistent AI that researches for you, remembers what matters, tells you what you're missing, and helps you build from what it learns.**

![status](https://img.shields.io/badge/status-Phase%200%20·%20Architecture-1f6feb)
![license](https://img.shields.io/badge/license-MIT-2ea043)
![built as](https://img.shields.io/badge/built%20as-a%20learning%20project-8957e5)
![cost](https://img.shields.io/badge/dev%20cost-%240–10%2Fmo-2ea043)

</div>

---

## What this is

A **research second brain** — not a chatbot, not a PDF search box, not a paper feed.

It runs four loops that feed each other:

```mermaid
flowchart LR
    W[External world<br/>papers · web · code · datasets] --> R
    R[🔎 Research<br/>find · read · analyse] --> K[📚 Knowledge<br/>extract · verify · connect]
    K --> D[📡 Recommendation<br/>monitor · rank · surface]
    K --> B[🔨 Build<br/>spec · code · experiment]
    D --> K
    B -->|results become knowledge| K
    K --> U([You — ask questions, get sourced answers])
```

| It **is** | It is **not** |
|---|---|
| A system that turns evidence into structured, sourced knowledge | A RAG chatbot over PDFs |
| Proactive — it comes to you with what's worth your attention | A paper-recommendation feed |
| A model of *what you know* and *what you're missing* | A pile of AI summaries |
| A bridge from research → project spec → working code | A framework demo |
| Built by hand, one layer at a time, to actually learn the stack | An autonomous agent that acts without approval |

Full design: **[docs/master-blueprint.md](docs/master-blueprint.md)** · vision, architecture, knowledge model, agent design, evaluation, collaboration → [`docs/`](docs/).

---

## How we build it: **the same system, ten times**

The single most important idea in this project:

> **Every phase rebuilds the same product with the next layer of technology.**
> We are not adding random features. We are re-implementing one spine — and each
> re-implementation teaches one slice of the AI/ML stack. We adopt the next
> technology only when evaluation proves the current one can't keep up.

So each phase below is written the same way:

- **Goal** — one sentence.
- **What we build** — the concrete deliverable.
- **The pipeline at this phase** — a diagram of the system *as it stands now*.
- **Stack** — what it's built with, and why.
- **How we build it** — the actual steps.
- **What changes from the previous phase** — swapped · removed · added.
- **What carries over unchanged** — so it's clear this is evolution, not a restart.
- **You'll learn** — the concepts this phase forces you to understand.
- **Exit gate** — the bar you must clear before moving on.

### The whole roadmap at a glance

| Phase | We rebuild the system with… | New capability unlocked | You learn |
|---|---|---|---|
| **0** | Words — architecture & docs | A shared, agreed design | System & knowledge modelling |
| **1** | **n8n** visual workflow | First end-to-end research pipeline | APIs, RAG mechanics, orchestration |
| **2** | **Raw Python**, no frameworks | Full control of every component | RAG from first principles |
| **3** | **LangChain → LangGraph** | Stateful, branching orchestration | What frameworks abstract |
| **4** | An **agent** + tools | The system decides what to do | Planning, tool use, controlled autonomy |
| **5** | A **persistent knowledge core** | Real long-term memory with provenance | Knowledge representation, trust, Obsidian |
| **6** | A **recommendation engine** | It comes to you, proactively | Ranking, feedback loops, attention |
| **7** | A **build bridge** to a coding agent | Research → project spec → code | Context assembly, spec generation |
| **8** | A **benchmark suite** | Measured quality, not vibes | Evaluation methodology, A/B testing |
| **9** | A **fine-tuned adapter** (LoRA/QLoRA) | A model tuned to one proven weak spot | PEFT, dataset curation, honest comparison |
| **10** | A **production service** | Deployed, monitored, multi-user | FastAPI, observability, CI/CD |

> Directories currently exist for a subset of these (`phase-01-n8n` … `phase-06-finetuning`).
> They will be realigned to the ten phases above — see [master-blueprint §18.3](docs/master-blueprint.md).

---

## Phase 0 — Architecture & Documentation

> **Goal.** Agree on *what* we're building and *how it progresses* before writing a line of product code.

**What we build.** The `docs/` tree: vision, master blueprint, knowledge model, agent design, evaluation framework, roadmap, collaboration guide, and the first Architecture Decision Record.

**What carries over.** Everything. These documents are the spec that every later phase implements.

**You'll learn.** How to model a system before building it; why the knowledge model is harder than the AI layer; the difference between architecture and implementation.

**Exit gate.** ✅ Both collaborators have read and agreed the architecture. *(This phase is essentially done.)*

---

## Phase 1 — The n8n Prototype

> **Goal.** Get one real research query to travel the entire pipeline — search → analyse → store → notify — using a visual tool where every step is inspectable.

### What we build

An **n8n workflow** you trigger with a topic (say *"retrieval-augmented generation evaluation"*). It:

1. searches arXiv for recent papers on that topic,
2. de-duplicates the results,
3. for each paper, asks an LLM to **summarise it and score its relevance** (0–1),
4. extracts metadata and key claims into a structured record,
5. stores the records (JSON / SQLite) and embeds each summary into a vector DB,
6. sends you a **digest** of the top papers over Telegram.

A working, useful tool in a weekend — deliberately small.

### The pipeline at this phase

```mermaid
flowchart TD
    T[Trigger<br/>manual or schedule] --> S[Search arXiv API<br/>by topic + date range]
    S --> DD[Collect and de-duplicate]
    DD --> LOOP{For each paper}
    LOOP --> SUM[LLM node<br/>summarise + relevance score]
    SUM --> EX[Extract metadata<br/>title · authors · claims]
    EX --> ST[(Store<br/>JSON / SQLite)]
    EX --> EM[Embed summary]
    EM --> QD[(Qdrant<br/>vector DB)]
    EX --> DG[Build digest]
    DG --> TG[Send Telegram digest]
```

### Stack

| Tool | Role | Cost |
|---|---|---|
| **n8n** (self-hosted, Docker) | Visual orchestrator — the "laboratory" | 🟢 free |
| **arXiv API** | Paper source | 🟢 free |
| **Anthropic / OpenAI API** | Summarise + score (cheap model) | 🟡 ~$1–5/mo |
| **Qdrant** (Docker) | Store summary embeddings | 🟢 free |
| **SQLite / JSON file** | Store structured records | 🟢 free |
| **Telegram Bot API** | Deliver the digest | 🟢 free |

Bring the infra up with the repo's compose file:

```bash
cp .env.example .env      # add your API keys
docker compose up -d      # Qdrant + n8n
# n8n → http://localhost:5678   ·   Qdrant → http://localhost:6333
```

### How we build it

1. **Import the workflow skeleton** into n8n, or build it node by node following [`docs/learning/01-n8n.md`](docs/learning/01-n8n.md).
2. **arXiv search node** — HTTP request to the arXiv API; parse the Atom XML; handle pagination and its rate limit.
3. **De-dupe** — key on arXiv ID; drop anything already in SQLite.
4. **Loop + LLM node** — one call per paper with a strict prompt that returns JSON: `{summary, relevance, methods, key_claims, limitations}`.
5. **Storage nodes** — append the JSON record to SQLite; call Qdrant upsert with the embedded summary + payload (id, title, score).
6. **Digest node** — sort by relevance, take the top N, format Markdown, send to Telegram.
7. **Export** the finished workflow to `phase-01-n8n/workflows/` and commit it.

### What changes from Phase 0

| | |
|---|---|
| ➕ Added | A running system; live API integrations; a vector DB with real data; a notification channel |
| 🔁 Swapped | Prose architecture → an executable workflow |
| ➖ Removed | Nothing |

### What carries over unchanged

The `docs/` architecture is the blueprint we're implementing. The knowledge model, the four loops, the cost and security principles — all still govern the build.

### You'll learn

API integration (auth, pagination, rate limits, errors) · prompt engineering for reliable structured output · what an embedding is and how similarity search works · what chunking does · **what RAG actually is** as a mechanism, not a buzzword.

### Exit gate

You can point at **every node** and say exactly what it does and what code would replace it if n8n vanished tomorrow.

---

## Phase 2 — Raw Python RAG

> **Goal.** Rebuild Phase 1 in plain Python with **no workflow tool and no framework**, so you own and understand every component.

### What we build

The same pipeline — topic in, digest out — as a small Python package with real, separable modules and a test suite. This is where n8n's convenient boxes become code you wrote.

### The pipeline at this phase

```mermaid
flowchart LR
    Q[topic or query]
    subgraph ING[ingestion]
      A[arxiv.py] --> P[pdf_parser.py] --> C[cleaner.py]
    end
    subgraph IDX[index]
      CH[chunker.py] --> EMB[embedder.py] --> VS[(Qdrant)]
    end
    subgraph RET[retrieval]
      R[retriever.py] --> RR[reranker.py]
    end
    Q --> A
    C --> CH
    Q --> R
    VS --> R
    RR --> GEN[llm client + prompts + parser<br/>summarise · score · extract claims]
    GEN --> STO[store.py → SQLite]
    GEN --> DIG[digest.py → Telegram]
    GEN --> EVAL[evaluation/ metrics.py]
```

### Stack

| Tool | Role |
|---|---|
| **Python + httpx** | Replaces every n8n HTTP node |
| **Sentence Transformers** (local) | Embeddings + cross-encoder reranking — no embedding API |
| **PyMuPDF** | Real PDF text extraction (two-column layouts, etc.) |
| **Qdrant Python client** | Same vector DB, now driven from code |
| **Anthropic / OpenAI SDK** | LLM calls, directly |
| **APScheduler / cron** | Replaces the n8n schedule trigger |
| **pytest** | The thing n8n never gave you |

### How we build it

1. Scaffold `phase-02-rag/` with the module layout from [`docs/learning/02-rag.md`](docs/learning/02-rag.md).
2. Port each n8n node to a function; write a test for each as you go.
3. Implement **chunking properly** — compare fixed / sentence / recursive strategies.
4. Implement retrieval you control — top-k, MMR, then add cross-encoder reranking.
5. Build the **evaluation harness**: a 10–20 question set with expected papers; compute Recall@K, Precision@K, MRR.
6. Run Phase 1 and Phase 2 on the same queries; compare metrics and cost.

### What changes from Phase 1

| | |
|---|---|
| 🔁 Swapped | n8n workflow → Python package · n8n HTTP/AI/schedule nodes → `httpx` / SDK / APScheduler · visual boxes → tested functions |
| ➕ Added | Controlled chunking · local embeddings · reranking · a real evaluation harness · structured-output parsing you wrote |
| ➖ Removed | n8n entirely |

### What carries over unchanged

The same sources (arXiv), the same LLM APIs, **the same Qdrant instance and data**, the same Telegram digest, the same overall pipeline shape. Only the glue changed.

### You'll learn

Every component of RAG and *why it exists* · why retrieval quality beats model quality · how chunking decisions ripple downstream · how to measure whether the system actually works.

### Exit gate

You can explain every component and every design choice, and you have **baseline evaluation numbers** to hold future versions against.

---

## Phase 3 — Framework Integration (LangChain → LangGraph)

> **Goal.** Re-express the pipeline with a framework — *after* you've felt the problems it solves — and add real stateful orchestration only if the workflow needs it.

### What we build

The Phase 2 pipeline rebuilt on **LangChain** components (document loaders, text splitters, vector stores, retrievers, chains). Then, if the research flow genuinely needs branching, loops, retries, or human-approval pauses, we lift it into a **LangGraph** state graph.

### The pipeline at this phase

```mermaid
flowchart TD
    Q[query] --> PLAN[Query planning chain]
    PLAN --> RETR[Retriever<br/>LangChain vector store + reranker]
    RETR --> GRADE{Results good enough?}
    GRADE -- no --> REFORM[Reformulate query]
    REFORM --> RETR
    GRADE -- yes --> SYNTH[Synthesis chain<br/>summarise · compare · score]
    SYNTH --> HITL{Store this knowledge?}
    HITL -- approve --> STORE[(Knowledge store)]
    HITL -- reject --> DROP[discard]
    SYNTH --> DIG[Digest]
```

### Stack

| Added | Role |
|---|---|
| **LangChain** | Loaders, splitters, retrievers, tool interfaces — standard components |
| **LangGraph** | State, nodes, edges, conditional routing, checkpointing — *only if justified* |

### How we build it

1. Replace hand-rolled loaders/splitters/retrievers with LangChain equivalents; keep your evaluation harness pointed at the output.
2. Re-run the benchmark — the framework version must **match or beat** raw Python.
3. List concretely what still feels awkward (state passed by hand, no retry logic, no place for human approval).
4. If that list is real, model the flow as a LangGraph graph: nodes for plan / retrieve / grade / synthesise / approve, with a loop back on poor retrieval.

### What changes from Phase 2

| | |
|---|---|
| 🔁 Swapped | Custom pipeline glue → LangChain components · linear `main.py` → LangGraph state graph (if adopted) |
| ➕ Added | Tool abstraction · conditional routing · retry-on-poor-retrieval · a human-approval checkpoint · run checkpointing |
| ➖ Removed | Bespoke orchestration code that the framework now covers |

### What carries over unchanged

Your ingestion and retrieval *logic*, Qdrant and its data, the evaluation set and baseline numbers, every external source.

### You'll learn

What LangChain abstracts and what it doesn't · when a framework helps and when it's in the way · whether your workflow truly needs a stateful graph or if chains are enough.

### Exit gate

The framework version is measurably as good as Phase 2, **and** you can name specific limitations that only an agent (Phase 4) would fix.

---

## Phase 4 — Agent System

> **Goal.** Let the system *decide* what to do — which source, which tool, whether to dig deeper — instead of following a fixed script.

### What we build

A **single agent with tools** (multi-agent is explicitly *not* the starting point). The agent plans a research question into sub-questions, chooses tools, tracks session state, and stops at human-approval points before writing knowledge. Every tool is a function you already wrote in Phases 2–3.

### The pipeline at this phase

```mermaid
flowchart TD
    Q[research question] --> AG((Agent<br/>plan → act → observe → repeat))
    AG <--> T1[search tool]
    AG <--> T2[retrieve + rerank tool]
    AG <--> T3[analyse / extract-claims tool]
    AG <--> T4[critique tool]
    AG <--> T5[knowledge-store tool]
    AG --> STATE[(session state<br/>sub-questions · sources seen · budget)]
    AG --> APP{Human approval}
    APP -- yes --> KS[(Knowledge core)]
    AG --> ANS[Answer + citations]
```

### Stack

| Added | Role |
|---|---|
| **LangGraph agent loop** | Plan / act / observe cycle with persistent state |
| **Tool schema layer** | Your Phase 2–3 functions exposed as agent tools |
| **Agent eval metrics** | Tool-selection accuracy, wasted calls, cost per session |
| **Permission levels (L1–L6)** | What the agent may do vs what needs a human |

### How we build it

1. Wrap search / retrieve / analyse / critique / store as typed tools.
2. Define the session state schema (from [`docs/agent-design.md`](docs/agent-design.md)).
3. Give the agent a planning step and a stop condition (answer is grounded, or budget spent).
4. Insert human-approval before any L3+ action (writing knowledge, modifying the repo).
5. Add retry-with-reformulation on weak retrieval; forbid inventing sources.
6. Benchmark: does the agent beat the fixed Phase 3 pipeline on **quality or efficiency**?

### What changes from Phase 3

| | |
|---|---|
| 🔁 Swapped | Fixed chain/graph → an agent that chooses its own path |
| ➕ Added | Planning · tool selection · session state & budget · approval checkpoints · agent-specific evaluation |
| ➖ Removed | Hard-coded step ordering |

### What carries over unchanged

The tools *are* your existing functions. Qdrant, retrieval, the evaluation harness, the sources — all intact. The agent orchestrates; it doesn't replace.

### You'll learn

Agent architectures (ReAct, plan-and-execute) · function/tool calling · how to evaluate a *decision* · how to constrain an agent without lobotomising it.

### Exit gate

The agent **demonstrably** improves research quality or efficiency over the fixed pipeline — measured, not felt. (Multi-agent is considered only if evaluation here shows a single agent can't cope.)

---

## Phase 5 — Persistent Second Brain

> **Goal.** Turn "store a summary" into "extract structured, sourced, trust-graded knowledge that connects to everything already known."

### What we build

The **knowledge core**: a three-layer store plus the extraction pipeline that feeds it, plus a model of *your* knowledge.

```mermaid
flowchart LR
    IN[analysed paper] --> EXT[Extraction pipeline<br/>claims · methods · results · entities]
    EXT --> PROV[Attach provenance<br/>source · section · date · confidence]
    PROV --> TRUST[Trust level<br/>unverified → AI → cross-checked → human]
    subgraph CORE[Knowledge core]
      VDB[(Vector DB<br/>semantic search)]
      SDB[(Structured DB<br/>provenance · relationships · experiments)]
      VAULT[(Obsidian vault<br/>human-readable, wikilinked)]
    end
    TRUST --> VDB
    TRUST --> SDB
    TRUST --> VAULT
    SDB --> PKM[Personal knowledge model<br/>what you know · are learning · are missing]
```

### Stack

| Added | Role |
|---|---|
| **Structured DB** (SQLite → Postgres) | Provenance, relationships, temporal knowledge, experiments |
| **Obsidian vault + writer** | Human-readable knowledge graph; auto-generated wikilinked notes |
| **Sync pipeline** | note → embed → upsert to vector DB → update structured DB |
| **Knowledge schema** | `[FACT]/[CLAIM]/[HYPOTHESIS]/…`, trust levels, temporal links |

### How we build it

1. Build the extraction pipeline: analysed doc → structured claims with provenance.
2. Stand up the structured DB from the schema in [`docs/knowledge-model.md`](docs/knowledge-model.md).
3. Write the Obsidian note templates and the writer; wire the sync pipeline.
4. Add temporal handling — a claim can be *supported / challenged / revised* over time.
5. Start the personal knowledge model: seed what you know, let the system update it.
6. Process 50+ papers; check every claim traces back to a source.

### What changes from Phase 4

| | |
|---|---|
| 🔁 Swapped | "Save a summary blob" → extract structured knowledge with provenance & trust |
| ➕ Added | Three-layer store · Obsidian vault + sync · temporal knowledge · personal knowledge model · knowledge-graph links |
| ➖ Removed | The flat summaries table |

### What carries over unchanged

The agent and its tools, retrieval, Qdrant (now one layer of three), the sources, the evaluation harness (now also scoring knowledge quality).

### You'll learn

Knowledge representation that supports reasoning · provenance & trust in AI-extracted data · "searchable documents" vs "structured knowledge" · keeping three stores in sync.

### Exit gate

A working second brain: 50+ papers processed, every claim sourced, connections visible in Obsidian, and the system can answer *"where did this come from?"*

---

## Phase 6 — Proactive Recommendations

> **Goal.** Flip the system from reactive to proactive — it monitors the landscape and brings you what's worth your limited attention.

### What we build

A scheduled discovery loop that scores new work against your knowledge model and decides whether to notify you now, save it for a digest, or stay quiet.

```mermaid
flowchart TD
    CRON[Scheduled scan<br/>tracked topics + feeds] --> NEW[New candidates]
    NEW --> SCORE[Score vs your model<br/>relevance · novelty · gap-fit · recency − duplication]
    SCORE --> DECIDE{Threshold}
    DECIDE -- high --> NOW[Notify now]
    DECIDE -- medium --> WEEK[Weekly digest]
    DECIDE -- low --> QUIET[Save silently]
    NOW --> LABEL[Tag — New · Connection · Idea · Deep-dive · Remember · Related]
    LABEL --> FB[Capture feedback<br/>❤ / 👍 / 😐 / 👎 / read / saved]
    FB --> PREF[Update preference model]
    PREF --> SCORE
```

### Stack

| Added | Role |
|---|---|
| **Scheduler + source monitors** | RSS, arXiv listings, Semantic Scholar alerts |
| **Scoring model** | Weighted score over your knowledge graph + interests |
| **Feedback store + preference learner** | Turns your reactions into better ranking |
| **Notifier** | Telegram / email / Obsidian daily note |

### How we build it

1. Define tracked topics and feeds; schedule the scan.
2. Implement the scoring function; expose every weight so it's tunable.
3. Build the notification types and the *don't-notify* rules (attention budget).
4. Capture feedback on every recommendation; feed it back into the score.
5. Add the 70/20/10 exploration mix (core / adjacent / wildcard).
6. Add knowledge-gap detection: recurring concepts you've never stored.

### What changes from Phase 5

| | |
|---|---|
| 🔁 Swapped | You ask → it answers  ⟶  it watches → it tells you |
| ➕ Added | Scheduled monitoring · scoring model · feedback loop & preference learning · exploration mix · gap detection |
| ➖ Removed | Nothing — this is a new loop on top of the core |

### What carries over unchanged

The knowledge core, the agent, retrieval, the digest channel, the sources.

### You'll learn

Content-based ranking · feedback loops & preference learning · notification design & attention management · exploration vs exploitation.

### Exit gate

The system surfaces things you'd have missed **without** drowning you in notifications, and it measurably learns from your feedback.

---

## Phase 7 — Build Integration

> **Goal.** Close the loop — accumulated knowledge becomes a project spec handed to a coding environment, and results come back as new knowledge.

### What we build

A spec generator + context assembler that connects the second brain to a coding agent (Claude Code / IDE). The brain is the **context provider**, not the code host.

```mermaid
flowchart LR
    IDEA[idea<br/>from research · recommendation · you] --> CTX[Assemble context<br/>relevant knowledge · papers · past experiments · decisions]
    CTX --> SPEC[Generate project spec<br/>problem · architecture · tech choices w/ provenance · eval plan]
    SPEC --> CODE[Coding environment<br/>Claude Code / IDE agent]
    CODE --> EXP[Build and experiment]
    EXP --> RES[Results · decisions · rejected approaches]
    RES --> KC[(Knowledge core)]
```

### What changes from Phase 6

| | |
|---|---|
| 🔁 Swapped | Knowledge is browsable → knowledge is *actionable* as specs |
| ➕ Added | Context assembler · spec generator · experiment/result capture back into the core |
| ➖ Removed | Nothing |

### What carries over unchanged

The entire core, the agent, recommendations. This phase *consumes* them.

### You'll learn

Context assembly & retrieval for code generation · grounding technical decisions in stored evidence · treating experiments as first-class knowledge.

### Exit gate

The context handed to the coding environment measurably helps, and generated specs cite real stored knowledge with provenance.

---

## Phase 8 — Evaluation & Optimization

> **Goal.** Make quality a number. Every subsystem gets a benchmark and an A/B harness.

### What we build

The formal evaluation suite. Evaluation has run since Phase 2 as gates; here it becomes a system: datasets, regression tests, dashboards, cost/latency tracking.

```mermaid
flowchart TD
    SUITE[Evaluation suite] --> RQ[Retrieval<br/>Recall@K · Precision@K · MRR · nDCG]
    SUITE --> AQ[Answers<br/>faithfulness · citation correctness · completeness]
    SUITE --> AG[Agent<br/>tool accuracy · wasted calls · cost · latency]
    SUITE --> RC[Recommendations<br/>precision · novelty · gap-detection]
    SUITE --> KQ[Knowledge<br/>provenance completeness · temporal accuracy]
    RQ --> AB[A/B harness<br/>version N vs N−1]
    AQ --> AB
    AG --> AB
    RC --> AB
    KQ --> AB
```

### What changes from Phase 7

| | |
|---|---|
| 🔁 Swapped | Ad-hoc phase gates → a standing benchmark suite |
| ➕ Added | Versioned eval datasets · regression tests · A/B testing · cost/latency dashboards |
| ➖ Removed | "It feels better" as an argument |

### What carries over unchanged

Every subsystem — this phase measures them, changes none of their logic.

### You'll learn

Evaluation methodology for retrieval, generation, agents, and recommenders · building benchmark datasets · A/B testing for architecture decisions.

### Exit gate

Any future change can be stated as *"moved metric X by Y on dataset Z."*

---

## Phase 9 — Fine-tuning Research (LoRA / QLoRA)

> **Goal.** Only if Phase 8 isolated a *specific* failure mode with 500+ examples: fine-tune a small local model for that one job.

### What we build

A LoRA/QLoRA adapter on a 7–8B base (Mistral 7B / Llama 3.1 8B) targeting the proven weak spot — e.g. structured claim extraction — plus an honest comparison.

```mermaid
flowchart LR
    FAIL[Phase 8 failure mode] --> DATA[Curate training pairs<br/>from your vault]
    DATA --> TUNE[LoRA / QLoRA fine-tune]
    TUNE --> CMP{Compare on held-out set}
    CMP --> B1[base + prompting]
    CMP --> B2[RAG + prompting]
    CMP --> B3[RAG + LoRA]
    CMP --> B4[RAG + QLoRA]
```

### What changes from Phase 8

| | |
|---|---|
| 🔁 Swapped | Prompt-only calls for *one task* → a fine-tuned adapter for that task |
| ➕ Added | Training-data curation · PEFT training runs · base-vs-tuned comparison |
| ➖ Removed | Nothing — fine-tuning augments; RAG, agent, core all stay |

### What carries over unchanged

The full system. This is a targeted swap of one model call, nothing more.

### You'll learn

LoRA / QLoRA mechanics · dataset construction from real usage · catastrophic forgetting · when fine-tuning is and isn't worth it.

### Exit gate

The tuned model **beats** base + prompting on that failure mode, on held-out data. If it doesn't, we don't ship it.

---

## Phase 10 — Production

> **Goal.** Turn the local system into a deployed, monitored service others can use.

### What we build

A **FastAPI** service wrapping the core, with auth, background workers, observability, cost tracking, and a deployment pipeline.

```mermaid
flowchart TD
    C[clients<br/>Obsidian · web · CLI] --> API[FastAPI<br/>auth · rate limit]
    API --> CORE[(Knowledge core + agent)]
    API --> WK[Background workers<br/>scans · ingestion · digests]
    CORE --> OBS[Observability<br/>traces · metrics · cost per request]
    WK --> OBS
    OBS --> CI[CI/CD → deploy]
```

### What changes from Phase 9

| | |
|---|---|
| 🔁 Swapped | Local scripts & cron → API service + worker queue |
| ➕ Added | Auth · multi-user · full tracing (OpenTelemetry) · cost tracking · CI/CD · deployment |
| ➖ Removed | "Runs on my machine" |

### What carries over unchanged

All research / knowledge / recommendation / build logic. It's now behind an API.

### You'll learn

API design · background job processing · observability in production · deployment & CI/CD · multi-tenant concerns.

### Exit gate

Someone who isn't you can use it, and you can see (and afford) exactly what it costs per request.

---

## Core principles (they govern every phase)

1. **Knowledge ≠ documents.** Documents are evidence; the system reasons over extracted, structured knowledge.
2. **Every important claim has provenance** — source, section, confidence, date, verification status.
3. **AI knowledge ≠ human-verified knowledge.** Trust pipeline: Unverified → AI Extracted → Cross-checked → Human Verified → Trusted.
4. **The system models *your* knowledge** — and your gaps.
5. **Recommendations optimise attention, not volume.** It knows when *not* to interrupt.
6. **Knowledge changes over time** — claims get supported, challenged, revised, superseded.
7. **Projects and experiments become knowledge** — decisions and dead ends included.
8. **Agents have controlled permissions** — read / suggest / create / modify / run / deploy, with human approval for the risky end.
9. **Everything important is evaluatable** — measured, not felt.
10. **The core knowledge layer is platform-independent** — Obsidian is one interface, not the brain.
11. **Architecture before tools** — design the data and the flow first, pick the framework second.
12. **Simplest thing that meets the demonstrated requirement** — no multi-agent, no fine-tuning, no graph DB until evaluation demands it.

---

## Repository structure

```
personal-research-intelligence/
├── README.md                     ← you are here
├── docker-compose.yml            Qdrant + n8n for local dev
├── docs/
│   ├── master-blueprint.md       ★ canonical design (start here)
│   ├── vision.md                 the problem & the goal
│   ├── architecture.md           system diagrams, storage, model router
│   ├── knowledge-model.md        knowledge representation, provenance, trust
│   ├── agent-design.md           capabilities, tools, permissions
│   ├── evaluation.md             what & how to measure
│   ├── roadmap.md                phase gates & tool map
│   ├── collaboration.md          how we work as a team (shared vs local)
│   ├── decisions/                Architecture Decision Records
│   └── learning/                 concept guide per phase
├── phase-01-n8n/ … phase-06-finetuning/   phase workspaces (to be realigned to the 10 phases)
├── scripts/                      setup.sh + seed/reset utilities
├── experiments/                  standalone experiments
└── tests/
```

---

## Cost

Designed to be **free-to-near-free** through Phase 9.

| Component | Strategy | Cost |
|---|---|---|
| GitHub (private repo + collaborator) | — | 🟢 $0 |
| n8n, Qdrant, Docker, Obsidian, SQLite | Self-hosted / local | 🟢 $0 |
| Embeddings & reranking | Sentence Transformers, local | 🟢 $0 |
| Lightweight LLM tasks | Ollama, local (small models only) | 🟢 $0 |
| Reasoning LLM calls | Model router — cheap model default, strong model only when needed | 🟡 $0–10/mo |
| Cloud hosting | Phase 10 only | 🔴 monitor |

---

## Working on this together

`main` always works. Split work **by capability, not by file**. Branch per feature, merge via PR.
What's shared through git vs kept local (n8n exports, vault, secrets, vector data) → **[docs/collaboration.md](docs/collaboration.md)**.

```bash
git clone https://github.com/trevorblue/personal-research-intelligence
cd personal-research-intelligence
cp .env.example .env        # add keys
bash scripts/setup.sh       # venv + Qdrant + n8n
```

---

<div align="center">

**License:** MIT — see [LICENSE](LICENSE)  ·  **Design:** [docs/master-blueprint.md](docs/master-blueprint.md)

*Built progressively, on purpose.*

</div>
