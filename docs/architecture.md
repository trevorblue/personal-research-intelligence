# Master Architecture

## System Overview

```
                    ┌──────────────────────┐
                    │     YOUR INTERESTS   │
                    │  Knowledge + History │
                    └──────────┬───────────┘
                               │
                               ▼
                      ┌─────────────────┐
                      │  Agent System   │
                      │  (Capabilities) │
                      └────────┬────────┘
                               │
             ┌─────────────────┼─────────────────┐
             ▼                 ▼                 ▼
          Search            RAG            Knowledge
        Web/Papers       Documents           Graph
             │                 │                 │
             └─────────────────┼─────────────────┘
                               ▼
                    ┌─────────────────────┐
                    │ Research Analysis   │
                    └──────────┬──────────┘
                               │
                ┌──────────────┴──────────────┐
                ▼                             ▼
          User asks                    Agent discovers
          a question                   something useful
                │                             │
                ▼                             ▼
             Answer                      Recommendation
                │                             │
                └──────────────┬──────────────┘
                               ▼
                    Read / Explain / Save
                               │
                               ▼
                       Knowledge Base
                               │
                       ┌───────┴───────┐
                       ▼               ▼
                  Feedback          Build loop
                  loop              (projects)
                       │               │
                       └───────┬───────┘
                               ▼
                        Personalization
```

## The Four Core Loops

### Loop 1 — Research (Reactive)

You ask a question. The system researches it.

```
Research Question
       ↓
Query Planning (decompose into sub-questions)
       ↓
Source Search (arXiv, Semantic Scholar, web, RSS)
       ↓
Document Retrieval
       ↓
Filter / Deduplicate
       ↓
Relevance Ranking
       ↓
Text Extraction
       ↓
Chunking
       ↓
Analysis (methods, claims, results, limitations)
       ↓
Synthesis (compare across papers, identify patterns)
       ↓
Answer with Citations + Provenance
       ↓
Store Knowledge (if approved)
```

### Loop 2 — Knowledge (Internal Metabolism)

The system's process for turning documents into trustworthy knowledge.

```
SOURCE (where it came from)
       ↓
DOCUMENT (the raw material)
       ↓
EVIDENCE (specific sections, tables, figures)
       ↓
CLAIM (what the paper asserts — with provenance)
       ↓
INTERPRETATION (what the AI or you think it means)
       ↓
KNOWLEDGE (verified, connected, structured)
       ↓
RELATIONSHIP (how it connects to other knowledge)
       ↓
INSIGHT / HYPOTHESIS (patterns, potential implications)
       ↓
IDEA (something worth pursuing)
       ↓
PROJECT (concrete plan)
       ↓
EXPERIMENT (implementation and testing)
       ↓
RESULT (what happened)
       ↓
NEW KNOWLEDGE (feeds back into the system)
```

Every piece of knowledge carries:

- **Source** — where it came from (paper, section, table)
- **Extraction date** — when it was captured
- **Confidence** — how certain we are
- **Status** — `[FACT]` / `[CLAIM]` / `[INTERPRETATION]` / `[HYPOTHESIS]` / `[QUESTION]` / `[IDEA]`
- **Trust level** — Unverified → AI Extracted → AI Cross-checked → Human Verified → Trusted
- **Temporal context** — when the claim was made, whether it's been challenged or superseded

### Loop 3 — Recommendation (Proactive)

The system comes to you.

```
Continuous Monitoring of Research Sources
       ↓
New Papers / Articles Detected
       ↓
Relevance Model (compare against your interests + knowledge graph)
       ↓
Score = w₁(Relevance) + w₂(Novelty) + w₃(Importance)
      + w₄(Interest) + w₅(KnowledgeGap) + w₆(Recency)
      - w₇(Duplicate)
       ↓
Threshold Decision
       ├── High score → Notify now
       ├── Medium score → Add to weekly digest
       └── Low score → Suppress
       ↓
Notification with Type Label
       ├── 🆕 New — something genuinely new appeared
       ├── 🧩 Connection — links two things you've studied separately
       ├── 💡 Potential Idea — agent notices a research opportunity
       ├── 🔥 Deep Dive — important work in an area you care about
       ├── 🧠 Remember — something you saved that's worth revisiting
       └── 🔗 Related — adjacent to your interests (horizon expansion)
       ↓
User Interaction
       ├── ❤️ Very interesting
       ├── 👍 Useful
       ├── 😐 Not interested
       ├── 👎 Irrelevant
       ├── 📖 Read completely
       ├── 💾 Saved
       └── 💡 Generated research idea
       ↓
Update Preference Model
       ↓
Better Recommendations
```

**Exploration mix:**
- 70% → closely related to your interests
- 20% → adjacent areas
- 10% → completely unexpected but potentially valuable

**The recommendation system asks more than "what paper should you read?":**
- What should I learn?
- What am I missing?
- What connects to what I already know?
- What contradicts something I believe?
- What technique should I try?
- What project could I build?
- What question have I repeatedly encountered but never resolved?
- What research direction appears promising?

### Loop 4 — Build (Knowledge → Action)

```
Idea Emerges (from research, recommendation, or your own thinking)
       ↓
Retrieve Relevant Knowledge from Second Brain
       ↓
Research Gaps / Related Work
       ↓
Project Specification
       ├── Problem statement
       ├── Target users
       ├── Requirements
       ├── Architecture
       ├── Components
       ├── Technology choices (with reasoning from knowledge base)
       ├── Database schema
       ├── API specification
       ├── Agent architecture (if applicable)
       ├── Evaluation strategy
       ├── Development roadmap
       └── Relevant research (with provenance)
       ↓
Hand Context to Coding Environment (Claude Code / IDE)
       ↓
Build
       ↓
Experiment
       ↓
Results → Feed Back into Knowledge Store
```

The second brain provides Claude Code (or any coding tool) with:

> "Here is what I've already learned about this problem, here are the papers, here are my notes, here are previous experiments, here are the design decisions, and here are the unresolved questions."

The coding environment doesn't rediscover everything you've already learned.

## Storage Architecture

Three complementary layers:

```
                 ┌── Vector DB (Qdrant/Chroma)
                 │   → semantic search for the agent
                 │
Knowledge Core ──┼── Structured DB (SQLite/PostgreSQL)
                 │   → metadata, provenance, relationships, experiments
                 │
                 └── File-based (Obsidian vault / Markdown)
                     → human-readable, wikilinked knowledge graph
```

**Sync pipeline:** Note lands in Obsidian → auto-embed → upsert to vector DB + update structured DB.

**Platform independence:** The knowledge core is the source of truth. Interfaces consume it:

```
                 ┌── Obsidian (manual browsing)
Knowledge Core ──┼── Web app (future)
                 ├── Chat interface (Q&A)
                 ├── API (programmatic access)
                 └── Agents (autonomous access)
```

## Model Architecture (Cost Control)

A model router, not one LLM for everything:

```
                     REQUEST
                        │
                        ▼
                 TASK CLASSIFIER
                        │
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
      LIGHTWEIGHT    NORMAL         HARD
          │             │             │
          ▼             ▼             ▼
     Local model    Cheap API     Strong API
     (Ollama/       (mini/flash   (Claude/GPT-4
      SBERT)         models)       class)
```

| Task | Model Tier | Example |
|------|-----------|---------|
| Embeddings | Local | Sentence Transformers |
| Classification | Local | Small Ollama model |
| Simple extraction | Local/Cheap API | Ollama or mini model |
| Metadata extraction | Cheap API | GPT-4o-mini / Claude Haiku |
| Normal explanation | Mid-tier API | Claude Sonnet / GPT-4o |
| Complex synthesis | Strong API | Claude Opus / GPT-4 class |
| Development/testing | Local | Ollama |

## Observability

Every major operation should be traceable:

```
User question
 ↓
Agent decision (which capability invoked, why)
 ↓
Tool used (search, retrieval, etc.)
 ↓
Search query (what was searched)
 ↓
Documents retrieved (what came back)
 ↓
Chunks selected (what was relevant)
 ↓
LLM call (prompt, model, tokens, cost, latency)
 ↓
Answer (what was produced)
```

## Security & Privacy

Once the system contains your notes, unpublished ideas, code, and project plans — it's sensitive.

**Key decisions (to be made per phase):**
- What stays local vs. goes to an API?
- What gets logged?
- Read vs. write permissions (separate)
- Agent authority levels (see agent-design.md)
- What can an agent write? What can it execute?

## Human Approval Layer

The AI proposes; you decide what becomes trusted knowledge.

```
Research found something
       ↓
AI extracts knowledge
       ↓
┌────────────────────────────┐
│ Approve / Edit / Reject    │
└────────────────────────────┘
       ↓
Permanent Knowledge
```

Especially for: permanent knowledge, important claims, project decisions, code changes, deployment.
