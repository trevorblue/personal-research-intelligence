<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
  <img alt="Personal Research Intelligence — a research second brain, built ten times over" src="docs/assets/banner-light.svg">
</picture>

An AI system that researches continuously, turns what it finds into **structured
knowledge with provenance**, remembers it, tells you what you're missing, and
hands that accumulated context to a coding environment when you want to build
something.

It is deliberately built **ten times**. Same product, next layer of technology
each pass. The system is the syllabus.

---

## The four loops

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/loops-dark.svg">
  <img alt="World feeds Research, which feeds the Knowledge core, which feeds Recommendation, You, and Build — with Recommendation and Build feeding results back into Knowledge" src="docs/assets/loops-light.svg">
</picture>

|  | it **is** | it is **not** |
|---|---|---|
| 01 | a system that turns evidence into sourced, structured knowledge | a RAG chatbot over PDFs |
| 02 | proactive — it brings you what deserves your attention | a paper-recommendation feed |
| 03 | a model of what *you* know, and what you're missing | a pile of AI summaries |
| 04 | a bridge from research to project spec to working code | a framework demo |
| 05 | built by hand, one layer at a time, to actually learn the stack | an agent that acts without your approval |

Design in full: **[docs/master-blueprint.md](docs/master-blueprint.md)** ·
Everything to read and study: **[docs/resources.md](docs/resources.md)**

---

## The method

> **Every phase rebuilds the same product with the next layer of technology.**
>
> Not a feature backlog. One spine, re-implemented — and each re-implementation
> forces one slice of the stack to become properly understood. A technology is
> adopted only when evaluation shows the current one can no longer keep up.

That is why each phase below is written as a **delta**: what got swapped out,
what got added, and what survived untouched. If a phase can't state what it
removes, it isn't a rebuild — it's scope creep.

### At a glance

| # | rebuilt with | unlocks | you learn |
|---|---|---|---|
| **00** | words — architecture and docs | an agreed design | system and knowledge modelling |
| **01** | **n8n**, visually | first end-to-end pipeline | APIs, RAG mechanics, orchestration |
| **02** | **raw Python**, no frameworks | control of every component | RAG from first principles |
| **03** | **LangChain → LangGraph** | stateful, branching flow | what frameworks abstract |
| **04** | **an agent** and tools | the system decides its own path | planning, tool use, bounded autonomy |
| **05** | **a knowledge core** | real memory, with provenance | knowledge representation, trust |
| **06** | **a scoring loop** | it comes to you, unprompted | ranking, feedback, attention |
| **07** | **a build bridge** | research becomes running code | context assembly, spec generation |
| **08** | **a benchmark suite** | measured quality, not vibes | evaluation methodology |
| **09** | **a LoRA adapter** | one proven weak spot, fixed | PEFT, dataset curation |
| **10** | **a deployed service** | someone else can use it | FastAPI, observability, CI/CD |

### What actually gets rebuilt

Read this the way you'd read a build matrix. Every row is a subsystem; every
column is the same product, re-implemented. Filled squares are where a subsystem
is introduced, outlined squares where it is torn down and rebuilt, dots where it
carries over untouched. Most rows are mostly dots — that is the point.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/system-map-dark.svg">
  <img alt="Matrix of nineteen subsystems against eleven phases, showing where each subsystem is introduced, rebuilt, or carried unchanged" src="docs/assets/system-map-light.svg">
</picture>

### How to read a phase

```text
datasheet ....... status, stack, what it replaces, what survives, the gate
prose ........... what we build, and how
diagram ......... the system as it stands at this phase
delta ........... a literal diff against the phase before
resources ....... learn (depth) · teach (for onboarding a collaborator)
```

---
---

# 00 · Architecture and documentation

```text
STATUS ......... done
BUILDS ......... the design every later phase implements
STACK .......... prose, diagrams, argument
REPLACES ....... nothing
SURVIVES ....... all of it — this is the spec
GATE ........... both collaborators have read and agreed it
```

Vision, master blueprint, knowledge model, agent design, evaluation framework,
roadmap, collaboration rules, and the first Architecture Decision Record. No
product code. The point is to make the expensive decisions on paper, where
changing your mind is free.

**Learn** — [Building Effective AI Agents](https://www.anthropic.com/engineering/building-effective-agents) (Anthropic) for the simplicity argument that governs the whole roadmap · [Knowledge Graphs](https://arxiv.org/abs/2003.02320) (Hogan et al.), chapters on identity, context and provenance · [How to Take Smart Notes](https://takesmartnotes.com/) for why atomicity and linking matter · [Architecture Patterns with Python](https://www.cosmicpython.com/), free online, for the repository/service-layer shape of the knowledge core.

**Teach** — [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) (Microsoft, 21 lessons, MIT) · [Learn Git Branching](https://learngitbranching.js.org/) before the first PR.

---

# 01 · The n8n prototype

```text
STATUS ......... next up
BUILDS ......... one research query travelling the whole pipeline
STACK .......... n8n · arXiv API · LLM API · Qdrant · SQLite · Telegram
REPLACES ....... nothing — first running system
SURVIVES ....... the pipeline shape, re-implemented by every later phase
GATE ........... explain every node, and the code that would replace it
```

### What we build

An n8n workflow you hand a topic — say *retrieval-augmented generation
evaluation*. It searches arXiv, de-duplicates, asks an LLM to **summarise and
score each paper for relevance**, extracts metadata and key claims into a
structured record, stores those records and embeds each summary, then sends you
a **digest** of what's worth reading.

A genuinely useful tool in a weekend. Deliberately small. n8n is chosen here for
one reason: **you can watch the data move.** Every intermediate value is visible,
which is worth a great deal before anyone writes Python.

### The pipeline

```mermaid
flowchart TD
    T[trigger<br/>manual or schedule] --> S[search arXiv<br/>topic + date range]
    S --> DD[collect and de-duplicate]
    DD --> LOOP{for each paper}
    LOOP --> SUM[LLM node<br/>summarise + score relevance]
    SUM --> EX[extract metadata<br/>title · authors · claims · limitations]
    EX --> ST[(store<br/>JSON / SQLite)]
    EX --> EM[embed summary]
    EM --> QD[(Qdrant)]
    EX --> DG[assemble digest]
    DG --> TG[send to Telegram]
```

### Stack

| tool | role | cost |
|---|---|---|
| n8n, self-hosted via Docker | visual orchestrator — the laboratory | free |
| arXiv API | paper source, no key, generous limits | free |
| Anthropic / OpenAI API | summarise and score, cheap tier | ~$1–5/mo |
| Qdrant, Docker | summary embeddings | free |
| SQLite / JSON | structured records | free |
| Telegram Bot API | delivery | free |

```bash
cp .env.example .env      # add your keys
docker compose up -d      # n8n :5678 · qdrant :6333
```

### How we build it

1. **arXiv search node** — HTTP request, parse the Atom XML, respect the rate limit, handle pagination.
2. **De-duplicate** — key on arXiv ID, drop anything already in SQLite.
3. **Loop + LLM node** — one call per paper, strict prompt returning `{summary, relevance, methods, key_claims, limitations}`.
4. **Storage** — append the record to SQLite; upsert the embedded summary to Qdrant with its payload.
5. **Digest** — sort by relevance, take top N, format, send.
6. **Export** the workflow JSON to `phase-01-n8n/workflows/` and commit it.

### Delta

```diff
# 01 against 00
+ a running system
+ live API integrations, real rate limits, real failures
+ a vector store with actual data in it
+ a delivery channel
  unchanged: docs/ remains the spec being implemented
```

### Resources

**Learn**

| resource | why this one |
|---|---|
| [n8n AI workflow tutorial](https://docs.n8n.io/advanced-ai/intro-tutorial/) | Official, current, and exactly our pipeline shape |
| [arXiv API user manual](https://info.arxiv.org/help/api/user-manual.html) | Read the rate-limit section *before* you write the loop |
| [Self-hosting n8n with Docker](https://docs.n8n.io/hosting/installation/docker/) | Community Edition, what we're running |
| [Instructor](https://python.useinstructor.com/) | Structured output done properly — field order is prompt order |
| [Qdrant concepts](https://qdrant.tech/documentation/concepts/) | Points, collections, payloads. Twenty minutes well spent |
| [n8n AI workflow templates](https://n8n.io/workflows/?categories=AI) | Read other people's workflows to learn node idioms |

**Teach** — [Qdrant Essentials](https://qdrant.tech/course/essentials/) free course · [tokenizer playground](https://tiktokenizer.vercel.app/) to make context windows and cost concrete · own one node end to end and open the PR for it.

---

# 02 · Raw Python RAG

```text
STATUS ......... not started
BUILDS ......... the same pipeline, no workflow tool, no framework
STACK .......... Python · httpx · Sentence Transformers · PyMuPDF · Qdrant · pytest
REPLACES ....... n8n, entirely
SURVIVES ....... sources, LLM APIs, Qdrant and its data, the digest
GATE ........... explain every component and design choice; baseline metrics exist
```

### What we build

Topic in, digest out — as a Python package with separable, tested modules. This
is where n8n's convenient boxes become code you wrote and can debug. **The most
important phase in the roadmap.** Everything after it is easier or harder
depending on how honestly this one is done.

### The pipeline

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
    RR --> GEN[llm — client · prompts · parser<br/>summarise · score · extract claims]
    GEN --> STO[store.py to SQLite]
    GEN --> DIG[digest.py to Telegram]
    GEN --> EVAL[evaluation — metrics.py]
```

### How we build it

1. Port each n8n node to a function. Write its test as you go.
2. Chunk **properly** — compare fixed, recursive and semantic on the same papers.
3. Own retrieval — top-k, then MMR, then add a cross-encoder reranker.
4. Build the evaluation harness: 10–20 research questions with known-good papers; compute Recall@K, Precision@K, MRR.
5. Run phase 01 and 02 on the same queries. Compare quality **and** cost.

### Delta

```diff
# 02 against 01
- n8n, and every visual node with it
- n8n HTTP / AI / schedule nodes
+ Python package, src layout, tested modules
+ httpx · provider SDK · APScheduler
+ chunking strategy you chose and can defend
+ local embeddings — no embedding API, no per-token cost
+ cross-encoder reranking
+ an evaluation harness, and the first real numbers
  unchanged: arXiv, LLM APIs, Qdrant and its data, Telegram digest
```

### Resources

**Learn**

| resource | why this one |
|---|---|
| [Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/) ch. 1–8 | Free. RAG is applied IR; skipping this means a retriever you can't debug |
| [RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch) | Each stage in isolation, concept-first |
| [Chunking strategies](https://www.pinecone.io/learn/chunking-strategies/) | The standard reference on fixed vs recursive vs semantic |
| [Evaluating chunking](https://research.trychroma.com/evaluating-chunking) (Chroma) | Measurements, not opinion — where the sane defaults come from |
| [Sentence Transformers](https://www.sbert.net/) | Read *Training Overview* even if you never train: bi- vs cross-encoders |
| [Cross-encoders](https://www.sbert.net/examples/applications/cross-encoder/README.html) | The two-stage retrieve-then-rerank pattern in one page |
| [PDF parsing tools compared](https://arxiv.org/abs/2410.09871) | Measured, across document types. Read before choosing |
| [PyMuPDF](https://pymupdf.readthedocs.io/) | Fast, no ML, best word-order preservation. The right default |
| [ir_measures](https://ir-measur.es/) | Consistent metric definitions — removes a whole class of bug |
| [uv](https://docs.astral.sh/uv/) · [Ruff](https://docs.astral.sh/ruff/) | Identical environments across two machines, zero style arguments |

**Teach** — chunk one paper three ways and compare what retrieval returns · implement Recall@K by hand before importing anything · [IR book](https://nlp.stanford.edu/IR-book/) ch. 8 on evaluation.

**The lesson to extract:** retrieval quality dominates model quality. A better LLM cannot rescue the wrong chunks.

---

# 03 · Framework integration

```text
STATUS ......... not started
BUILDS ......... the pipeline re-expressed on LangChain, then LangGraph if warranted
STACK .......... LangChain · LangGraph (conditional)
REPLACES ....... hand-rolled pipeline glue
SURVIVES ....... your ingestion and retrieval logic, Qdrant, the eval set
GATE ........... matches or beats phase 02, and you can name what only an agent fixes
```

### What we build

Phase 02 rebuilt on LangChain components — loaders, splitters, vector stores,
retrievers, tools. Then, **only if** the flow genuinely needs branching, loops,
retries and human-approval pauses, lifted into a LangGraph state graph.

The purpose is not to adopt a framework. It is to be able to say precisely what
the framework abstracts, having already written that code yourself.

### The pipeline

```mermaid
flowchart TD
    Q[query] --> PLAN[query planning chain]
    PLAN --> RETR[retriever<br/>vector store + reranker]
    RETR --> GRADE{results good enough?}
    GRADE -- no --> REFORM[reformulate query]
    REFORM --> RETR
    GRADE -- yes --> SYNTH[synthesis chain<br/>summarise · compare · score]
    SYNTH --> HITL{store this knowledge?}
    HITL -- approve --> STORE[(knowledge store)]
    HITL -- reject --> DROP[discard]
    SYNTH --> DIG[digest]
```

### Delta

```diff
# 03 against 02
- bespoke orchestration glue the framework now covers
- linear main.py
+ LangChain loaders, splitters, retrievers, tool interfaces
+ conditional routing and retry-on-poor-retrieval
+ a human-approval checkpoint with somewhere to pause
+ run checkpointing — resume instead of restart
  unchanged: ingestion and retrieval logic, Qdrant data, eval set and baselines
```

### Resources

| resource | why this one |
|---|---|
| [LangChain docs](https://python.langchain.com/docs/introduction/) | Read *Concepts*. Skim the how-tos — they date fast |
| [LangGraph docs](https://langchain-ai.github.io/langgraph/) | State, nodes, edges, checkpointers — worth knowing even if unadopted |
| [LangGraph human-in-the-loop](https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/) | Implements our approval layer directly. Read closely |
| [LangChain Academy](https://academy.langchain.com/) | Free official LangGraph courses — the structured path |
| [LangGraph multi-agent patterns](https://langchain-ai.github.io/langgraph/concepts/multi_agent/) | Read it in order to decide *against* it, with reasons |
| [DeepLearning.AI short courses](https://www.deeplearning.ai/courses/) | ~90 min each, by the library authors, free to audit |

**The question to keep asking:** what is this abstracting, and could I have written it? If "easily", the abstraction costs more than it returns.

---

# 04 · Agent system

```text
STATUS ......... not started
BUILDS ......... a single agent with tools, and the state to run a research session
STACK .......... LangGraph agent loop · typed tools · permission levels
REPLACES ....... fixed step ordering
SURVIVES ....... every tool is a function you already wrote
GATE ........... measurably better quality OR efficiency than the fixed pipeline
```

### What we build

An agent that plans a research question into sub-questions, chooses its own
tools, tracks session state and budget, and stops at approval points before
writing knowledge.

**Explicitly a single agent.** Multi-agent is not the starting point and may
never be the answer — it gets considered in this phase only if evaluation shows
one agent cannot cope. Capabilities first, agent count last.

### The pipeline

```mermaid
flowchart TD
    Q[research question] --> AG((agent<br/>plan · act · observe · repeat))
    AG <--> T1[search]
    AG <--> T2[retrieve and rerank]
    AG <--> T3[analyse and extract claims]
    AG <--> T4[critique]
    AG <--> T5[store knowledge]
    AG --> STATE[(session state<br/>sub-questions · sources seen · budget spent)]
    AG --> APP{human approval}
    APP -- granted --> KS[(knowledge core)]
    AG --> ANS[answer with citations]
```

### Delta

```diff
# 04 against 03
- hard-coded step ordering
+ planning — decompose a question before acting
+ tool selection, and the ability to measure whether it chose well
+ session state, cost budget, and a stop condition
+ approval gates on anything above read-and-suggest
+ retry with reformulation; never invent a source
  unchanged: the tools ARE your phase 02–03 functions; Qdrant; the eval harness
```

### Resources

**Learn**

| resource | why this one |
|---|---|
| [Building Effective AI Agents](https://www.anthropic.com/engineering/building-effective-agents) | Read before writing agent code. Workflows vs agents, five patterns, simplicity argued properly |
| [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) | Tool descriptions *are* prompts. Most agent failures start here |
| [ReAct](https://arxiv.org/abs/2210.03629) | Reason-and-act interleaving — the pattern under most agent loops |
| [Reflexion](https://arxiv.org/abs/2303.11366) | Self-critique loops, directly relevant to our critique capability |
| [Generative Agents](https://arxiv.org/abs/2304.03442) | Memory scored by recency, importance and relevance — feeds phase 06 |
| [LLM-based autonomous agents: a survey](https://arxiv.org/abs/2308.11432) | A map of the field. Skim, don't read |

**Teach** — [HF Agents Course](https://huggingface.co/learn/agents-course), free with certificate · [smolagents](https://github.com/huggingface/smolagents), an agent loop small enough to read in an afternoon.

---

# 05 · Persistent second brain

```text
STATUS ......... not started
BUILDS ......... the knowledge core — structured, sourced, trust-graded, temporal
STACK .......... SQLite/Postgres · Qdrant · Obsidian vault · GROBID
REPLACES ....... storing summaries as blobs
SURVIVES ....... the agent, retrieval, sources, the eval harness
GATE ........... 50+ papers processed; every claim answers "where did this come from?"
```

### What we build

The hardest part of the project. "Store a summary" becomes **extract structured
claims, attach provenance, assign a trust level, connect to what's already
known** — across three complementary stores, plus a model of what *you* know.

### The pipeline

```mermaid
flowchart LR
    IN[analysed paper] --> EXT[extraction<br/>claims · methods · results · entities]
    EXT --> PROV[provenance<br/>source · section · date · confidence]
    PROV --> TRUST[trust level<br/>unverified to AI to cross-checked to human]
    subgraph CORE[knowledge core]
      VDB[(vector DB<br/>semantic search)]
      SDB[(structured DB<br/>provenance · relations · experiments)]
      VAULT[(Obsidian vault<br/>human-readable, wikilinked)]
    end
    TRUST --> VDB
    TRUST --> SDB
    TRUST --> VAULT
    SDB --> PKM[personal knowledge model<br/>what you know · are learning · are missing]
```

### Delta

```diff
# 05 against 04
- the flat summaries table
- "the AI said so" as a sufficient basis for storage
+ structured claim extraction with span-level provenance
+ a trust pipeline — AI-extracted is not human-verified
+ temporal knowledge — claims get supported, challenged, revised, superseded
+ three-layer store and the sync pipeline that keeps them consistent
+ Obsidian vault, generated as plain Markdown plus YAML frontmatter
+ a model of the user, not only of the literature
  unchanged: agent, retrieval, Qdrant (now one layer of three), sources
```

### Resources

| resource | why this one |
|---|---|
| [Knowledge Graphs](https://arxiv.org/abs/2003.02320) (Hogan et al.) | The definitive survey. Identity, context and provenance chapters are our exact problem |
| [W3C PROV-O](https://www.w3.org/TR/prov-o/) | How to separate entity, activity and agent. Adopt the thinking, not necessarily the ontology |
| [SciERC](https://arxiv.org/abs/1808.09602) | A concrete entity/relation schema for scientific text — a starting ontology |
| [Enabling LLMs to generate text with citations](https://arxiv.org/abs/2305.14627) | Benchmark and metrics for citation quality, directly reusable |
| [FActScore](https://arxiv.org/abs/2305.14251) | Decompose into atomic facts, verify each. The right granularity for claims |
| [CiteCheck](https://arxiv.org/abs/2502.10881) | Does the cited source actually support the claim? |
| [GROBID](https://github.com/kermitt2/grobid) | Purpose-built academic PDF to structured XML — best for references and sections |
| [Obsidian Local REST API](https://github.com/coddingtonbear/obsidian-local-rest-api) | Our likely vault integration point — read, write, patch by heading |
| [How to Take Smart Notes](https://takesmartnotes.com/) | Our schema is a machine-readable Zettelkasten. Atomicity is load-bearing |
| [Andy Matuschak's notes](https://notes.andymatuschak.org/) | A working evergreen-note system, published. The best existing demonstration |
| [LightRAG](https://github.com/HKUDS/LightRAG) · [GraphRAG](https://arxiv.org/abs/2404.16130) | Read both before any graph decision. Cost difference is enormous |

**Hard rule:** every stored claim resolves to a real DOI or arXiv ID **and** a verifiable span — verified against the source API, not against the model's assertion.

---

# 06 · Proactive recommendations

```text
STATUS ......... not started
BUILDS ......... the loop that makes it come to you
STACK .......... scheduler · scoring model · feedback store · notifier
REPLACES ....... waiting to be asked
SURVIVES ....... the knowledge core, the agent, the digest channel
GATE ........... surfaces what you'd have missed, without drowning you
```

### What we build

A scheduled discovery loop that scores new work against your knowledge model,
then decides whether to interrupt you now, hold it for a digest, or stay quiet.
**Knowing when not to notify is the feature.**

### The pipeline

```mermaid
flowchart TD
    CRON[scheduled scan<br/>tracked topics and feeds] --> NEW[candidates]
    NEW --> SCORE[score against your model<br/>relevance · novelty · gap-fit · recency − duplication]
    SCORE --> DECIDE{threshold}
    DECIDE -- high --> NOW[notify now]
    DECIDE -- medium --> WEEK[weekly digest]
    DECIDE -- low --> QUIET[save silently]
    NOW --> LABEL[label — new · connection · idea · deep-dive · remember · related]
    LABEL --> FB[capture reaction]
    FB --> PREF[update preference model]
    PREF --> SCORE
```

### Delta

```diff
# 06 against 05
- you ask, it answers
+ it watches, and decides whether you need to know
+ a scoring function with every weight exposed and tunable
+ feedback capture, and preference learning from your reactions
+ an exploration mix — 70 core / 20 adjacent / 10 wildcard
+ knowledge-gap detection from recurring unstored concepts
+ an attention budget, and the discipline to stay quiet
  unchanged: knowledge core, agent, retrieval, delivery channel
```

### Resources

| resource | why this one |
|---|---|
| [Recommender Systems: The Textbook](https://link.springer.com/book/10.1007/978-3-319-29659-3) (Aggarwal) | Content-based filtering and evaluation chapters are the ones that apply to us |
| [Beyond accuracy](https://dl.acm.org/doi/10.1145/2043932.2043955) | Novelty, diversity, serendipity — exactly what we care about over raw accuracy |
| [Exploration in recommender systems](https://arxiv.org/abs/2109.03858) | Why pure exploitation degrades long-term usefulness |
| [Multi-armed and contextual bandits survey](https://arxiv.org/abs/1904.10040) | Our 70/20/10 mix is a bandit problem wearing a disguise |
| [Generative Agents](https://arxiv.org/abs/2304.03442) | Recency × importance × relevance scoring, borrowed almost directly |

**Our twist:** one user, no collaborative signal. This is pure content-based ranking against a personal knowledge model — so the cold-start and diversity literature matters far more than matrix factorisation.

---

# 07 · Build integration

```text
STATUS ......... not started
BUILDS ......... the bridge from knowledge to running code
STACK .......... context assembler · spec generator · coding agent
REPLACES ....... knowledge that is browsable but inert
SURVIVES ....... the entire core — this phase consumes it
GATE ........... generated specs cite real stored knowledge, and the context demonstrably helps
```

### What we build

The loop closes. Accumulated knowledge becomes a project specification handed to
a coding environment; results, decisions and rejected approaches come back as
new knowledge. The brain is the **context provider**, never the code host.

```mermaid
flowchart LR
    IDEA[idea<br/>from research · recommendation · you] --> CTX[assemble context<br/>knowledge · papers · past experiments · decisions]
    CTX --> SPEC[project spec<br/>problem · architecture · choices with provenance · eval plan]
    SPEC --> CODE[coding environment]
    CODE --> EXP[build and experiment]
    EXP --> RES[results · decisions · what was rejected and why]
    RES --> KC[(knowledge core)]
```

### Delta

```diff
# 07 against 06
- knowledge you can read but not act on
+ context assembly for code generation
+ spec generation grounded in stored evidence, with citations
+ experiments and results captured as first-class knowledge
+ six months later, "why didn't we use X?" has an answer
  unchanged: everything. this phase consumes the core, it does not alter it
```

### Resources

| resource | why this one |
|---|---|
| [Architecture Patterns with Python](https://www.cosmicpython.com/) | Free. The service-layer shape a spec generator wants |
| [PapersWithCode](https://paperswithcode.com/) | Links papers to implementations — feeds this loop directly |
| [ADR GitHub organisation](https://adr.github.io/) | Decision records are how experiments become durable knowledge |
| [Anthropic tool use](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview) | Schema-constrained generation for spec structure |

---

# 08 · Evaluation and optimisation

```text
STATUS ......... practised from phase 02, systematised here
BUILDS ......... a standing benchmark suite across every subsystem
STACK .......... RAGAS · DeepEval · promptfoo · ir_measures
REPLACES ....... ad-hoc phase gates
SURVIVES ....... every subsystem — this measures, it does not modify
GATE ........... any change can be stated as "moved metric X by Y on dataset Z"
```

```mermaid
flowchart TD
    SUITE[benchmark suite] --> RQ[retrieval<br/>Recall@K · Precision@K · MRR · nDCG]
    SUITE --> AQ[answers<br/>faithfulness · citation correctness · completeness]
    SUITE --> AGT[agent<br/>tool accuracy · wasted calls · cost · latency]
    SUITE --> RC[recommendations<br/>precision · novelty · gap detection]
    SUITE --> KQ[knowledge<br/>provenance completeness · temporal accuracy]
    RQ --> AB[A/B harness<br/>version N against N−1]
    AQ --> AB
    AGT --> AB
    RC --> AB
    KQ --> AB
```

### Delta

```diff
# 08 against 07
- "it feels better" as an argument
+ versioned evaluation datasets
+ regression tests — quality can no longer silently degrade
+ an A/B harness for architecture decisions
+ cost and latency tracked per operation
  unchanged: every subsystem. this phase measures them, it changes none of them
```

### Resources

| resource | why this one |
|---|---|
| [RAGAS](https://docs.ragas.io/) · [paper](https://arxiv.org/abs/2309.15217) | Reference-free RAG metrics — faithfulness, context precision and recall |
| [DeepEval](https://deepeval.com/) | Pytest-style, broadest metric library, component-level tracing |
| [promptfoo](https://www.promptfoo.dev/) | Config-driven comparison — the lightest way to start A/B testing |
| [trec_eval](https://github.com/usnistgov/trec_eval) | The reference implementation. Sanity-check your own metrics against it |
| [BEIR](https://github.com/beir-cellar/beir) · [paper](https://arxiv.org/abs/2104.08663) | How badly retrievers generalise. Motivates building your own set |
| [Evaluating AI systems](https://www.anthropic.com/engineering/evaluating-ai-systems) | Practical guidance on evals that mean something |
| [Survey of hallucination in LLMs](https://arxiv.org/abs/2311.05232) | Know which failure modes your system can actually produce |

**Do this early:** hand-build 10–20 questions with known-good papers *before* automating anything. A small honest eval set beats a large generated one.

---

# 09 · Fine-tuning research

```text
STATUS ......... conditional — only if phase 08 proves a specific failure mode
BUILDS ......... one LoRA/QLoRA adapter for one proven weak spot
STACK .......... PEFT · TRL · Unsloth or Axolotl · Mistral 7B / Llama 3.1 8B class
REPLACES ....... prompt-only calls, for that single task
SURVIVES ....... RAG, the agent, the core — fine-tuning augments, never replaces
GATE ........... beats base-plus-prompting on held-out data, or it doesn't ship
```

```mermaid
flowchart LR
    FAIL[a failure mode phase 08 isolated] --> DATA[curate training pairs<br/>from your own vault]
    DATA --> TUNE[LoRA / QLoRA fine-tune]
    TUNE --> CMP{compare on held-out data}
    CMP --> B1[base + prompting]
    CMP --> B2[RAG + prompting]
    CMP --> B3[RAG + LoRA]
    CMP --> B4[RAG + QLoRA]
```

### Delta

```diff
# 09 against 08
- prompt-only inference for one specific, measured weak spot
+ a curated training set drawn from your accumulated knowledge
+ a LoRA/QLoRA adapter, and an honest four-way comparison
+ the option to run that task locally, without API cost
  unchanged: everything else. this is one model call swapped, nothing more
```

### Resources

| resource | why this one |
|---|---|
| [LoRA](https://arxiv.org/abs/2106.09685) | The original. Short and readable |
| [QLoRA](https://arxiv.org/abs/2305.14314) | Why a 7B fine-tune fits on consumer hardware |
| [Hugging Face PEFT](https://huggingface.co/docs/peft) | The library — LoRA, DoRA and friends |
| [TRL](https://huggingface.co/docs/trl) | SFT and preference trainers in one place |
| [Unsloth](https://github.com/unslothai/unsloth) | Faster and leaner on one consumer GPU; free notebooks |
| [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | YAML-driven, reproducible runs — which is what an experiment needs |
| [Practical tips for fine-tuning](https://magazine.sebastianraschka.com/p/practical-tips-for-finetuning-llms) | Honest, experiment-backed guidance on rank, alpha, learning rate |

**Why this phase is last:** roughly 500 clean examples beat 5,000 noisy ones — and the vault *is* the dataset. It cannot exist before phase 05 has run for a while.

---

# 10 · Production

```text
STATUS ......... not started
BUILDS ......... a deployed, observable, multi-user service
STACK .......... FastAPI · ARQ + Redis · OpenTelemetry · Docker · CI/CD
REPLACES ....... "runs on my machine"
SURVIVES ....... all research, knowledge, recommendation and build logic
GATE ........... someone who isn't you can use it, and you can see what it costs
```

```mermaid
flowchart TD
    C[clients<br/>Obsidian · web · CLI] --> API[FastAPI<br/>auth · rate limiting]
    API --> CORE[(knowledge core and agent)]
    API --> WK[background workers<br/>scans · ingestion · digests]
    CORE --> OBS[observability<br/>traces · metrics · cost per request]
    WK --> OBS
    OBS --> CI[CI/CD to deploy]
```

### Delta

```diff
# 10 against 09
- local scripts and cron
- a system only its authors can run
+ FastAPI service with auth and rate limiting
+ a real job queue — retries, dead-letter, survives process death
+ full tracing to OpenTelemetry GenAI conventions
+ cost tracking per request, CI/CD, deployment
  unchanged: all research, knowledge, recommendation and build logic
```

### Resources

| resource | why this one |
|---|---|
| [FastAPI docs](https://fastapi.tiangolo.com/) | Read *Bigger Applications* and *Dependencies* before structuring anything |
| [ARQ](https://arq-docs.helpmanual.io/) | Async-native Redis queue — the natural fit for async FastAPI |
| [OpenTelemetry GenAI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) | The vendor-neutral LLM span standard. Instrument to this and stay portable |
| [Langfuse](https://langfuse.com/docs) | Open source, self-hostable, OTel-compatible — fits our free-and-local rule |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | OTel-native, strong RAG debugging views, runs locally |
| [The Twelve-Factor App](https://12factor.net/) | Old and still correct |

**Retrofit tracing early.** "Why did it choose that paper, what did it cost, where did the thirty seconds go" is unanswerable after the fact.

---
---

## Principles

These hold across every phase. Violating one is an [ADR](docs/decisions/), not a commit.

```text
01  knowledge is not documents        documents are evidence; we reason over what we extract
02  every claim carries provenance    source, section, confidence, date, verification state
03  AI-extracted is not verified      unverified → AI → cross-checked → human → trusted
04  the system models you             what you know, are learning, believe, have rejected
05  and models your gaps              what you probably don't know yet, and should
06  attention over volume             it must know when NOT to interrupt
07  knowledge changes                 claims get supported, challenged, revised, superseded
08  experiments become knowledge      including the dead ends, and why they died
09  agents have bounded authority     read · suggest · create · modify · run · deploy
10  everything important is measured  not felt
11  the core is platform-independent  Obsidian is one interface, never the brain
12  architecture before tools         design the data and the flow; pick the framework second
13  simplest thing that works         no multi-agent, no graph DB, no fine-tune without evidence
```

---

## Layout

```text
personal-research-intelligence/
├── README.md ....................... this file
├── docker-compose.yml .............. Qdrant + n8n, local dev
├── docs/
│   ├── master-blueprint.md ......... canonical design — start here
│   ├── resources.md ................ the full study library, 27 sections
│   ├── vision.md ................... the problem, and who it's for
│   ├── architecture.md ............. diagrams, storage, model routing
│   ├── knowledge-model.md .......... representation, provenance, trust, time
│   ├── agent-design.md ............. capabilities, tools, permissions
│   ├── evaluation.md ............... what to measure and how
│   ├── roadmap.md .................. phase gates and tool map
│   ├── collaboration.md ............ working as a team; shared vs local
│   ├── decisions/ .................. Architecture Decision Records
│   └── learning/ ................... concept guide per phase
├── phase-01-n8n/ ... phase-06-finetuning/ ..... phase workspaces
├── scripts/ ........................ setup.sh, seed and reset utilities
├── experiments/ .................... standalone experiments
└── tests/
```

> Phase directories currently cover a subset of the ten phases and will be
> realigned — see [master-blueprint §18.3](docs/master-blueprint.md).

---

## Cost

Free or near-free through phase 09. Money enters at exactly one place, and the
model router is what keeps it there.

| component | approach | cost |
|---|---|---|
| GitHub — private repo, collaborators | — | $0 |
| n8n · Qdrant · Docker · Obsidian · SQLite | self-hosted, local | $0 |
| embeddings and reranking | Sentence Transformers, local | $0 |
| lightweight LLM work | Ollama, small quantized models | $0 |
| research source APIs | arXiv · OpenAlex · Semantic Scholar · Crossref | $0 |
| reasoning LLM calls | routed — cheap tier default, strong tier on demand | $0–10/mo |
| cloud hosting | phase 10 only | monitor |

---

## Working together

`main` always works. Split by **capability, not by file**. Branch per feature,
merge by PR. What travels through git and what stays local — n8n exports, the
vault, secrets, vector data — is set out in
**[docs/collaboration.md](docs/collaboration.md)**.

```bash
git clone https://github.com/trevorblue/personal-research-intelligence
cd personal-research-intelligence
cp .env.example .env        # add keys
bash scripts/setup.sh       # env + Qdrant + n8n
```

**Teaching order matters.** Never introduce a tool before the problem it solves
has been felt: n8n before Python so orchestration is visible; raw Python before
LangChain so the abstraction means something; a fixed pipeline before an agent so
autonomy has a baseline to beat. A suggested ten-week track is in
[resources.md §27](docs/resources.md).

---

```text
MIT · docs/master-blueprint.md for the full design
```
