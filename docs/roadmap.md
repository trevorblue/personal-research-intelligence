# Roadmap

> Progressive but adaptive. Each phase has a learning objective, builds a capability, evaluates it, and then determines whether the next technology is actually justified.

## Current Phase: 0 — Architecture & Documentation

**Status:** In progress

## Phase Overview

### Phase 0 — Architecture & Documentation

**Learning objective:** System design, knowledge modeling, project planning.

**Deliverables:**
- [ ] Vision document
- [ ] Master architecture
- [ ] Knowledge model design
- [ ] Agent design (capabilities-first)
- [ ] Evaluation framework
- [ ] GitHub repository structure
- [ ] Cost architecture
- [ ] Tool/resource map for each phase

**What you should understand afterwards:**
- How to design a system before building it
- Why knowledge modeling is harder than the AI layer
- The difference between architecture and implementation

**Gate to Phase 1:** Architecture documents reviewed and agreed upon by all contributors.

---

### Phase 1 — n8n Prototype

**Learning objective:** AI workflows, APIs, RAG basics, tool calling, embeddings, vector databases, chunking, retrieval, structured outputs, workflow orchestration.

**What to build:**
- n8n workflow: research query → search arXiv → collect results → LLM summarize/score → store summaries → send digest notification
- Simple but functional end-to-end pipeline

**What you should understand afterwards:**
- How APIs work in practice (rate limits, pagination, error handling)
- What embeddings are and how similarity search works
- What chunking does and why it matters
- How prompts control LLM output quality
- What RAG actually is (not the buzzword — the mechanism)

**Evaluation criteria:**
- Does it return relevant papers for a given query?
- Are the summaries faithful to the source material?
- Can you actually use it for real research?

**Gate to Phase 2:** You can articulate exactly what n8n is doing for you at every step — and what you'd need to replace if n8n disappeared.

---

### Phase 2 — Raw Python RAG

**Learning objective:** RAG from first principles. Understand what n8n was hiding.

**What to build:**
- Rebuild the n8n workflow in Python. No frameworks. No LangChain.
- Components: ingestion, document processing, embedding, retrieval, ranking, LLM calls, structured output, storage

**Concepts to learn:**
- Chunking strategies (fixed, semantic, recursive)
- Embedding models (Sentence Transformers)
- Vector similarity (cosine, dot product)
- Retrieval strategies (top-k, MMR, hybrid)
- Prompt engineering for extraction and summarization
- Structured output parsing

**Resources:**
- Sentence Transformers documentation
- Qdrant documentation
- arXiv API documentation
- Semantic Scholar API documentation

**What you should understand afterwards:**
- Every component of a RAG pipeline and what it does
- Why retrieval quality matters more than LLM quality
- How chunking strategy affects everything downstream
- What "garbage in, garbage out" means for RAG

**Evaluation criteria:**
- Retrieval quality metrics (Recall@K, Precision@K) compared to Phase 1
- Answer faithfulness (does the answer match the source?)
- Cost per research query

**Gate to Phase 3:** You can explain every component of your RAG pipeline and why you made each design choice. Evaluation metrics are established.

---

### Phase 3 — Framework Integration (LangChain / LangGraph)

**Learning objective:** Framework abstractions — after understanding what they abstract.

**What to build:**
- Reimplement using LangChain components (document loaders, text splitters, embeddings, vector stores, retrievers, tools, chains)
- If the workflow needs state, branching, or loops → introduce LangGraph

**Concepts to learn:**
- Document loaders and text splitters
- Embeddings and vector stores
- Retrievers and rerankers
- Tools and tool calling
- Chains vs. agents
- LangGraph state, nodes, edges, conditional routing

**What you should understand afterwards:**
- What LangChain abstracts and what it doesn't
- When frameworks help and when they get in the way
- Whether your workflow actually needs stateful orchestration (LangGraph) or if chains suffice

**Evaluation criteria:**
- Same metrics as Phase 2, compared
- Development velocity: is the framework actually helping?
- Flexibility: can you modify the pipeline easily?

**Gate to Phase 4:** Evaluation shows the framework version matches or exceeds raw Python, AND you can identify specific limitations that agent capabilities would address.

---

### Phase 4 — Agent System

**Learning objective:** Capabilities, tools, state, controlled autonomy.

**What to build:**
- Agent system with the capabilities defined in agent-design.md
- Start with single agent + tools, not multi-agent
- State management for research sessions
- Human approval for knowledge storage
- Tool-use evaluation

**Concepts to learn:**
- Agent architectures (ReAct, plan-and-execute, etc.)
- Tool calling and function calling
- State management in LangGraph
- Human-in-the-loop patterns
- Agent evaluation

**What you should understand afterwards:**
- When an agent adds value vs. when a fixed pipeline is sufficient
- How to evaluate agent decisions (did it choose the right tool?)
- How to control agent behavior without over-constraining it

**Evaluation criteria:**
- Agent tool-selection accuracy
- Unnecessary tool calls (wasted compute/money)
- Research quality compared to Phase 3
- Cost per research session

**Gate to Phase 5:** The agent system demonstrably improves research quality OR efficiency compared to the fixed pipeline.

---

### Phase 5 — Persistent Second Brain

**Learning objective:** Knowledge storage, Obsidian integration, vector DB, knowledge graph.

**What to build:**
- Knowledge extraction pipeline (documents → structured knowledge)
- Provenance tracking
- Trust pipeline (unverified → verified)
- Obsidian vault writer (auto-generated, wikilinked notes)
- Vector DB sync
- Structured DB for metadata and relationships
- Personal knowledge model (what you know, learning, interested in)

**Concepts to learn:**
- Knowledge representation
- Graph-based knowledge models
- Obsidian plugin API (or file-based integration)
- Embedding updates and re-indexing

**What you should understand afterwards:**
- How to design a knowledge representation that supports reasoning
- The difference between "searchable documents" and "structured knowledge"
- How to maintain provenance and trust in AI-extracted information

**Evaluation criteria:**
- Can the system answer "where did this knowledge come from?"
- Does the knowledge graph surface meaningful connections?
- Is the Obsidian vault actually useful to browse?

**Gate to Phase 6:** You have a working second brain with 50+ papers processed, provenance tracked, and connections visible in Obsidian.

---

### Phase 6 — Proactive Recommendations

**Learning objective:** Recommendation engine, feedback loop, personalization.

**What to build:**
- Research source monitoring (scheduled searches)
- Relevance scoring model
- Notification system (Telegram / email / Obsidian daily note)
- Feedback capture (user interactions with recommendations)
- Preference model (learns from feedback)
- Exploration/exploitation balance (70/20/10)
- Knowledge gap detection

**Concepts to learn:**
- Recommendation systems (content-based filtering, collaborative filtering concepts)
- Feedback loops and preference learning
- Attention management and notification design
- Exploration vs. exploitation

**Evaluation criteria:**
- Recommendation precision (what fraction of notifications were useful?)
- Knowledge gap detection accuracy
- User satisfaction over time
- Does the system learn from feedback?

**Gate to Phase 7:** The recommendation system surfaces papers you wouldn't have found yourself, AND you're not overwhelmed by notifications.

---

### Phase 7 — Build Integration

**Learning objective:** Knowledge → project specs → coding environment.

**What to build:**
- Project specification generator (from knowledge base context)
- Claude Code / IDE integration
- Context assembly (retrieve relevant knowledge, papers, experiments, decisions)
- Project template scaffolding

**Evaluation criteria:**
- Does the context provided to the coding environment actually help?
- Are project specs grounded in stored knowledge (with provenance)?

---

### Phase 8 — Evaluation & Optimization

**Learning objective:** Scientific measurement of system quality.

**What to build:**
- Evaluation dataset (research questions + expected papers + expected claims + expected answers)
- Retrieval quality benchmarks (Recall@K, Precision@K, MRR, nDCG)
- Answer quality benchmarks (faithfulness, relevance, citation correctness)
- Agent performance benchmarks (tool-selection accuracy, cost, latency)
- Recommendation quality benchmarks
- A/B testing framework for comparing approaches

**This phase is ongoing from Phase 2 onward, but here it becomes systematic.**

---

### Phase 9 — Fine-tuning Research (LoRA / QLoRA)

**Prerequisite:** Evaluation has identified specific failure modes where the base model falls short, AND you have collected examples of the desired behavior.

**What to build:**
- Training data from your accumulated knowledge (paper → desired structured extraction)
- LoRA / QLoRA fine-tuning experiments
- Comparison: base LLM vs. RAG + prompting vs. RAG + LoRA vs. RAG + QLoRA
- Base model: Mistral 7B or Llama 3 8B class

**This is a legitimate ML experiment, not "let's fine-tune because it's cool."**

---

### Phase 10 — Production

**What to build:**
- FastAPI service
- Authentication
- Multi-user support (if applicable)
- Monitoring and observability
- Cost tracking
- Deployment pipeline

---

## Tool / Resource Map

For every stage, the initial implementation uses the cheapest/simplest option. Upgrades happen only when justified.

| Need | Phase 1 | Later |
|------|---------|-------|
| Search | arXiv API | + Semantic Scholar, Google Scholar, RSS |
| Text extraction | Simple PDF parser | Robust pipeline (PyMuPDF, marker, etc.) |
| Embeddings | Sentence Transformers (local) | Evaluate alternatives |
| Vector DB | Qdrant (local Docker) | Qdrant (scaled if needed) |
| Structured DB | SQLite | PostgreSQL |
| Knowledge notes | Markdown files | Obsidian vault with plugins |
| LLM (lightweight) | Ollama (small model) | Evaluate per-task |
| LLM (reasoning) | Claude/OpenAI API | Model router |
| Agent orchestration | n8n | Python → LangGraph |
| Notifications | Telegram bot | Multi-channel |
| Evaluation | Manual + basic metrics | Proper benchmark suite |
| Monitoring | Print statements / logs | OpenTelemetry / Prometheus |
| Deployment | Local | Docker → cloud (if needed) |

## Cost Architecture

| Symbol | Meaning |
|--------|---------|
| 🟢 | Free / local |
| 🟡 | Optional, low cost ($0–5/mo) |
| 🔴 | Potentially expensive (monitor carefully) |

| Component | Cost | Notes |
|-----------|------|-------|
| GitHub | 🟢 | Free for private repos + collaborators |
| n8n (self-hosted) | 🟢 | Community Edition |
| Qdrant (local) | 🟢 | Docker |
| Sentence Transformers | 🟢 | Local |
| SQLite | 🟢 | Local |
| Obsidian | 🟢 | Local |
| Ollama | 🟢 | Local (lightweight tasks) |
| Docker | 🟢 | Local |
| arXiv API | 🟢 | Free |
| Semantic Scholar API | 🟢 | Free tier |
| Telegram Bot API | 🟢 | Free |
| LLM API calls (cheap models) | 🟡 | ~$1–5/mo with routing |
| LLM API calls (strong models) | 🔴 | Minimize via routing |
| Cloud hosting (production) | 🔴 | Phase 10 only |
