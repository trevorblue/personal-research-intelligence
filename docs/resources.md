# Resource Library

```
────────────────────────────────────────────────────────────────────
  Every link here earns its place. Each entry says WHY it is here
  and WHEN in the roadmap it becomes relevant. Nothing is included
  for completeness alone.
────────────────────────────────────────────────────────────────────
```

**Two tracks.** Most sections are split:

- **Learn** — depth for the person implementing it.
- **Teach** — gentler, visual, hands-on material for onboarding a collaborator who is learning alongside the build.

**Legend.** `[paper]` primary research · `[docs]` official documentation · `[course]` structured learning · `[book]` long-form · `[tool]` a thing you install · `[ref]` lookup material

**Caveat.** Model leaderboards, pricing, and "best framework" claims go stale within months. Re-check anything marked `[dated]` at the moment you need it rather than trusting this file.

---

## Contents

| § | Topic | Phase |
|---|---|---|
| 1 | Foundations — LLMs, transformers, embeddings | 0 |
| 2 | Information retrieval theory | 0 · 2 |
| 3 | RAG — the pattern | 1 · 2 |
| 4 | Chunking | 2 |
| 5 | Embedding models | 2 |
| 6 | Vector databases & hybrid search | 1 · 2 |
| 7 | Reranking | 2 · 3 |
| 8 | Research source APIs | 1 |
| 9 | PDF & document parsing | 2 |
| 10 | Structured output & extraction | 2 |
| 11 | n8n & workflow orchestration | 1 |
| 12 | LangChain & LangGraph | 3 |
| 13 | Agents — design & patterns | 4 |
| 14 | Agent memory | 4 · 5 |
| 15 | Knowledge representation & graphs | 5 |
| 16 | Second-brain methodology | 5 |
| 17 | Obsidian integration | 5 |
| 18 | Recommender systems | 6 |
| 19 | Evaluation | 2 → 8 |
| 20 | Citation, grounding & hallucination | 5 · 8 |
| 21 | Observability | 4 → 10 |
| 22 | Fine-tuning — LoRA / QLoRA | 9 |
| 23 | Local inference | 2 → 9 |
| 24 | Production engineering | 10 |
| 25 | Python craft & tooling | all |
| 26 | Git & collaboration | all |
| 27 | Teaching track — a suggested order | all |

---

## 1 · Foundations — LLMs, transformers, embeddings

> Phase 0. Do not skip. Everything downstream is easier if these are solid.

### Learn

| Resource | Type | Why this one |
|---|---|---|
| [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | `[paper]` | The transformer. Read it once properly; you will refer back for years. |
| [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) — Jay Alammar | `[ref]` | The clearest visual explanation ever written of attention. Read it *before* the paper. |
| [Hugging Face LLM Course](https://huggingface.co/learn/llm-course) | `[course]` | 12 chapters, free, transformers → tokenization → fine-tuning. The best structured free path. |
| [Let's build GPT from scratch](https://www.youtube.com/watch?v=kCc8FmEb1nY) — Karpathy | `[course]` | Builds a transformer in ~2h of live code. Nothing else makes the mechanism this concrete. |
| [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) — Karpathy | `[course]` | The full series. If gradients and backprop are shaky, start here instead. |
| [Tokenizer playground](https://tiktokenizer.vercel.app/) | `[tool]` | Paste text, see tokens. Cures a lot of confusion about context windows and cost. |
| [Embeddings guide](https://www.pinecone.io/learn/vector-embeddings/) | `[ref]` | Short, practical framing of what a vector actually represents. |

### Teach

| Resource | Type | Why this one |
|---|---|---|
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) — Microsoft | `[course]` | 21 self-contained lessons, MIT-licensed, actively maintained. Ideal first assignment. |
| [The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/) | `[ref]` | Gets "similar meaning → similar vector" across without any maths prerequisite. |
| [What Is ChatGPT Doing…](https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/) — Wolfram | `[ref]` | Long but conversational. Good for someone who wants intuition, not equations. |

---

## 2 · Information retrieval theory

> Phase 0 and 2. RAG is applied IR. People who skip this build retrievers they cannot debug.

| Resource | Type | Why this one |
|---|---|---|
| [Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/) — Manning, Raghavan, Schütze | `[book]` | Free online. The canonical IR textbook. Ch. 1–8 cover indexing, scoring, and evaluation. |
| [Stanford CS276 — Information Retrieval](https://web.stanford.edu/class/cs276/) | `[course]` | Slides and handouts free. The [BM25 lecture](https://web.stanford.edu/class/cs276/handouts/lecture12-bm25etc.pdf) is the clearest derivation available. |
| [Pretrained Transformers for Text Ranking: BERT and Beyond](https://arxiv.org/abs/2010.06467) | `[book]` | The bridge from classical IR to neural retrieval. Free arXiv version. Long but definitive. |
| [BEIR benchmark](https://github.com/beir-cellar/beir) + [paper](https://arxiv.org/abs/2104.08663) | `[paper]` | Shows how badly retrievers generalise across domains. Motivates your own eval set. |
| [Dense Text Retrieval based on Pretrained Language Models: A Survey](https://arxiv.org/abs/2211.14876) | `[paper]` | Map of the dense-retrieval landscape if you want the full picture. |
| [rank_bm25](https://github.com/dorianbrown/rank_bm25) | `[tool]` | Twenty lines to add a lexical baseline. Always compare your dense retriever against BM25. |

**Concepts to be able to explain:** inverted index · TF-IDF · BM25 and its `k1`/`b` parameters · precision vs recall · Recall@K · MRR · nDCG · why nDCG needs graded relevance.

---

## 3 · RAG — the pattern

> Phase 1 and 2.

### Learn

| Resource | Type | Why this one |
|---|---|---|
| [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) | `[paper]` | The original RAG paper. Read it to see how narrow the original claim was. |
| [RAG for LLMs: A Survey](https://arxiv.org/abs/2312.10997) | `[paper]` | The best single map of naive → advanced → modular RAG. Use it as a menu of techniques. |
| [RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch) — LangChain | `[course]` | Notebook series building each RAG stage in isolation. Framework-flavoured but concept-first. |
| [Pinecone Learning Center](https://www.pinecone.io/learn/) | `[ref]` | Vendor-owned but genuinely good and mostly vendor-neutral on the fundamentals. |
| [Advanced RAG techniques](https://github.com/NirDiamant/RAG_Techniques) | `[ref]` | A catalogue of ~30 implemented RAG variants. Browse when a technique fails, not before. |

### Teach

| Resource | Type | Why this one |
|---|---|---|
| [Hugging Face Agents Course — Unit 3, Agentic RAG](https://huggingface.co/learn/agents-course) | `[course]` | Free, certificated, hands-on. Good motivation for someone who wants to *build* first. |
| [DeepLearning.AI short courses](https://www.deeplearning.ai/courses/) | `[course]` | ~90 min each, taught by the library authors. Free to audit. Pick the RAG and evaluation ones. |

---

## 4 · Chunking

> Phase 2. The single most under-rated decision in the pipeline.

| Resource | Type | Why this one |
|---|---|---|
| [Chunking strategies for LLM applications](https://www.pinecone.io/learn/chunking-strategies/) | `[ref]` | The standard reference on fixed / recursive / semantic splitting. |
| [Evaluating chunking strategies](https://research.trychroma.com/evaluating-chunking) — Chroma | `[paper]` | Actual measurements rather than opinion. Where the "recursive, ~400–512 tokens" default comes from. |
| [5 levels of text splitting](https://github.com/FullStackRetrieval-com/RetrievalTutorials) | `[course]` | Notebook walking character → recursive → document → semantic → agentic splitting. |
| [Late chunking](https://arxiv.org/abs/2409.04701) — Jina | `[paper]` | Embed the long document first, then chunk the token embeddings. Elegant fix for lost context. `[dated]` |

**The thing to internalise:** chunk boundaries destroy context. A claim split from its conditions becomes a false claim in your knowledge base. This matters more here than in a generic chatbot.

---

## 5 · Embedding models

> Phase 2. `[dated]` Everything in this section ages fast — re-check before committing.

| Resource | Type | Why this one |
|---|---|---|
| [Sentence Transformers docs](https://www.sbert.net/) | `[docs]` | The library. Read the *Training Overview* page even if you never fine-tune — it explains bi- vs cross-encoders. |
| [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard) | `[ref]` | `[dated]` Live rankings. Filter to *Retrieval*, not the overall average — they measure different things. |
| [MTEB paper](https://arxiv.org/abs/2210.07316) | `[paper]` | Explains what the leaderboard actually measures, and its limits. |
| [FlagEmbedding / BGE](https://github.com/FlagOpen/FlagEmbedding) | `[tool]` | BGE-M3 does dense + sparse + multi-vector in one model. Strong self-hosted default. |
| [BGE-M3 paper](https://arxiv.org/abs/2402.03216) | `[paper]` | Why one model can serve three retrieval modes. |
| [Nomic Embed](https://github.com/nomic-ai/nomic) | `[tool]` | Fully open weights + training data, long context. Good when reproducibility matters. |
| [FastEmbed](https://github.com/qdrant/fastembed) | `[tool]` | Lightweight ONNX embedding runtime, no torch dependency. Pairs cleanly with Qdrant. |

**Start with** `all-MiniLM-L6-v2` — small, fast, and the honest baseline. **Then measure** whether a bigger model actually moves your Recall@K before adopting it. Plan for re-embedding: changing model means re-indexing everything.

---

## 6 · Vector databases & hybrid search

> Phase 1 onward.

| Resource | Type | Why this one |
|---|---|---|
| [Qdrant documentation](https://qdrant.tech/documentation/) | `[docs]` | Our chosen store. Start with *Concepts → Points, Collections, Payload*. |
| [Hybrid search in Qdrant](https://qdrant.tech/articles/hybrid-search/) | `[ref]` | Explains fusion (RRF, RSF, DBSF) properly rather than hand-waving. |
| [Understanding SPLADE and sparse vectors](https://qdrant.tech/articles/sparse-vectors/) | `[ref]` | Learned sparse retrieval — keyword matching with semantic weighting. |
| [Build a hybrid search API](https://qdrant.tech/documentation/tutorials-develop/hybrid-search-fastembed/) | `[docs]` | Concrete dense + sparse tutorial you can adapt directly. |
| [Qdrant Essentials course](https://qdrant.tech/course/essentials/) | `[course]` | Free structured course including a hybrid-search project. Good for the teaching track. |
| [Chroma](https://docs.trychroma.com/) | `[docs]` | Simpler alternative. Worth knowing as the "just embed something quickly" option. |

**Design rule:** hybrid beats pure-dense on technical corpora, because papers are full of exact identifiers — model names, dataset names, metric names — that dense embeddings blur.

---

## 7 · Reranking

> Phase 2–3. The cheapest large quality win in the whole pipeline.

| Resource | Type | Why this one |
|---|---|---|
| [Cross-encoders](https://www.sbert.net/examples/applications/cross-encoder/README.html) — Sentence Transformers | `[docs]` | Bi-encoder retrieves wide, cross-encoder scores precisely. The two-stage pattern in one page. |
| [ColBERT](https://arxiv.org/abs/2004.12832) + [repo](https://github.com/stanford-futuredata/ColBERT) | `[paper]` | Late interaction — per-token vectors, precomputed. The middle ground between the two. |
| [ColBERTv2](https://arxiv.org/abs/2112.01488) | `[paper]` | The version people actually use. Denoised supervision plus residual compression. |
| [rerankers](https://github.com/AnswerDotAI/rerankers) | `[tool]` | One interface over cross-encoders, ColBERT, LLM rerankers, and APIs. Swap and measure. |

**Pattern:** retrieve k=100 cheaply, rerank to top 5–10, send only those to the LLM. Expect a meaningful nDCG@10 lift for a modest latency cost — but *measure it on your corpus*, don't assume the blog numbers.

---

## 8 · Research source APIs

> Phase 1. All free.

| Resource | Type | Why this one |
|---|---|---|
| [arXiv API user manual](https://info.arxiv.org/help/api/user-manual.html) | `[docs]` | Start here. Atom XML, generous limits, no key. Read the rate-limit section before looping. |
| [OpenAlex API](https://docs.openalex.org/) | `[docs]` | 250M+ works, no key, effectively CC0. Best for DOI resolution, authors, institutions, references. |
| [Semantic Scholar Academic Graph API](https://api.semanticscholar.org/) | `[docs]` | Best free citation graph, plus TL;DR summaries and influential-citation flags. |
| [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | `[docs]` | The authority for DOI metadata. Use it to canonicalise records from everywhere else. |
| [Unpaywall](https://unpaywall.org/products/api) | `[docs]` | Finds legal open-access PDFs for a DOI. The polite way to get full text. |
| [PapersWithCode](https://paperswithcode.com/) | `[ref]` | Links papers to implementations. Directly feeds the Build loop. |

**Practical note:** no single source is enough. arXiv for preprint recency, OpenAlex for structure, Semantic Scholar for citation traversal. Normalise everything onto DOI or arXiv ID early or you will drown in duplicates.

---

## 9 · PDF & document parsing

> Phase 2. Scientific PDFs are genuinely hard — two columns, formulae, tables, footnotes.

| Resource | Type | Why this one |
|---|---|---|
| [A Comparative Study of PDF Parsing Tools](https://arxiv.org/abs/2410.09871) | `[paper]` | Measured comparison across document categories. Read before choosing. |
| [PyMuPDF](https://pymupdf.readthedocs.io/) | `[tool]` | Fast, pure-Python, no ML. Best word-order preservation. The correct Phase-2 default. |
| [GROBID](https://github.com/kermitt2/grobid) | `[tool]` | Purpose-built for academic PDFs → structured TEI XML. Best-in-class for headers and references. |
| [Docling](https://github.com/docling-project/docling) | `[tool]` | Strong on body-text layout and tables; clean Markdown output. Heavier dependency. |
| [marker](https://github.com/datalab-to/marker) | `[tool]` | ML-based PDF → Markdown. Good fallback when layout defeats the others. |
| [Nougat](https://arxiv.org/abs/2308.13418) | `[paper]` | Neural OCR that recovers LaTeX for equations. Relevant if maths matters to you. |

**Recommended progression:** PyMuPDF first (Phase 2) → add GROBID when reference extraction and section structure start mattering (Phase 5) → reach for marker/Docling only for documents that defeat both.

---

## 10 · Structured output & extraction

> Phase 2 onward. This is how prose becomes knowledge.

| Resource | Type | Why this one |
|---|---|---|
| [Instructor](https://python.useinstructor.com/) | `[tool]` | Pydantic models as LLM schemas, with automatic validation-feedback retries. The pragmatic default. |
| [Pydantic docs](https://docs.pydantic.dev/) | `[docs]` | Learn `Field` descriptions and validators properly — they become your prompt. |
| [Outlines](https://dottxt-ai.github.io/outlines/) | `[tool]` | Constrained decoding — invalid tokens cannot be sampled. Stronger guarantee than retrying. |
| [Anthropic tool use](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview) | `[docs]` | Schema-constrained output via the tool interface. |
| [OpenAI structured outputs](https://platform.openai.com/docs/guides/structured-outputs) | `[docs]` | `strict: true` JSON-schema mode and its limitations. |

**Schema design rules that actually matter:** field order is prompt order, so put reasoning fields *before* conclusion fields · describe every field, the description is instruction · make uncertainty representable (`confidence`, `unclear`) or the model will invent certainty.

---

## 11 · n8n & workflow orchestration

> Phase 1.

| Resource | Type | Why this one |
|---|---|---|
| [n8n docs](https://docs.n8n.io/) | `[docs]` | The reference. |
| [Tutorial: build an AI workflow in n8n](https://docs.n8n.io/advanced-ai/intro-tutorial/) | `[docs]` | Official, current, and exactly our Phase-1 shape. |
| [Self-hosting n8n with Docker](https://docs.n8n.io/hosting/installation/docker/) | `[docs]` | Community Edition, free, our setup. |
| [n8n workflow templates — AI](https://n8n.io/workflows/?categories=AI) | `[ref]` | Read others' workflows to learn node idioms. Steal shamelessly. |
| [n8n Code node docs](https://docs.n8n.io/code/) | `[docs]` | You will need it. Note where you're writing code anyway — that's the Phase-2 signal. |

**Teaching value:** n8n makes data flow *visible*. A beginner can watch a document move through the pipeline. That is worth a great deal before anyone reads a line of Python.

---

## 12 · LangChain & LangGraph

> Phase 3. Approach after Phase 2, never before.

| Resource | Type | Why this one |
|---|---|---|
| [LangChain docs](https://python.langchain.com/docs/introduction/) | `[docs]` | Concepts section first. Skim the how-tos; they date quickly. |
| [LangGraph docs](https://langchain-ai.github.io/langgraph/) | `[docs]` | State, nodes, edges, checkpointers. The concepts are worth knowing even if you never adopt it. |
| [LangGraph — human-in-the-loop](https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/) | `[docs]` | Directly implements our approval layer. Read this one closely. |
| [LangChain Academy](https://academy.langchain.com/) | `[course]` | Free official LangGraph courses. The structured path. |
| [LangGraph multi-agent patterns](https://langchain-ai.github.io/langgraph/concepts/multi_agent/) | `[docs]` | Supervisor, swarm, hierarchical. Read it to *decide against* it with evidence. |

**The question to keep asking:** what is this abstracting, and could I have written it? If the answer is "easily", the abstraction is costing more than it gives.

---

## 13 · Agents — design & patterns

> Phase 4.

### Learn

| Resource | Type | Why this one |
|---|---|---|
| [Building Effective AI Agents](https://www.anthropic.com/engineering/building-effective-agents) — Anthropic | `[ref]` | **Read this before writing any agent code.** Workflows vs agents, five composable patterns, and a strong argument for simplicity. |
| [ReAct](https://arxiv.org/abs/2210.03629) | `[paper]` | Reason + act interleaving. The pattern under most agent loops. |
| [Chain-of-Thought prompting](https://arxiv.org/abs/2201.11903) | `[paper]` | Why "think before answering" changes behaviour. |
| [Toolformer](https://arxiv.org/abs/2302.04761) | `[paper]` | Early, clear framing of models learning when to call a tool. |
| [Reflexion](https://arxiv.org/abs/2303.11366) | `[paper]` | Self-critique loops — relevant to our critique capability. |
| [A Survey on LLM-based Autonomous Agents](https://arxiv.org/abs/2308.11432) | `[paper]` | Taxonomy of the field. Useful map, skim rather than read. |
| [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) | `[ref]` | Tool descriptions are prompts. This is where most agent failures actually originate. |

### Teach

| Resource | Type | Why this one |
|---|---|---|
| [HF Agents Course](https://huggingface.co/learn/agents-course) | `[course]` | Free certificate, 5 units + capstone, covers smolagents / LlamaIndex / LangGraph. The best guided path. |
| [smolagents](https://github.com/huggingface/smolagents) | `[tool]` | An agent loop small enough to read end to end in an afternoon. Excellent teaching object. |

---

## 14 · Agent memory

> Phase 4–5. Read critically — this space is loud, and much of it re-solves problems our knowledge core already handles.

| Resource | Type | Why this one |
|---|---|---|
| [MemGPT / Letta](https://arxiv.org/abs/2310.08560) + [repo](https://github.com/letta-ai/letta) | `[paper]` | Context management framed as an OS paging problem. The framing is the valuable part. |
| [Mem0](https://github.com/mem0ai/mem0) | `[tool]` | Widely adopted; vector + optional graph memory with user/session/agent scoping. |
| [Graphiti](https://github.com/getzep/graphiti) — Zep | `[tool]` | Temporal knowledge graph for agent memory. Closest existing thing to our temporal-knowledge requirement. |
| [Generative Agents](https://arxiv.org/abs/2304.03442) | `[paper]` | Memory stream + reflection + retrieval scored by recency/importance/relevance. Directly informs our recommendation scoring. |

**Our position:** the knowledge core *is* the memory system. These are references for design patterns and a sanity check on our schema — not dependencies to adopt.

---

## 15 · Knowledge representation & graphs

> Phase 5. The hardest part of this project.

| Resource | Type | Why this one |
|---|---|---|
| [Knowledge Graphs](https://arxiv.org/abs/2003.02320) — Hogan et al. | `[book]` | The definitive survey. Chapters on identity, context, and provenance are exactly our problem. |
| [W3C PROV-O](https://www.w3.org/TR/prov-o/) | `[ref]` | The standard provenance ontology. You need not adopt it, but read how it separates entity / activity / agent. |
| [SciERC](https://arxiv.org/abs/1808.09602) | `[paper]` | Entity and relation schema for scientific abstracts — a concrete starting ontology. |
| [GraphRAG](https://arxiv.org/abs/2404.16130) — Microsoft | `[paper]` | Community detection + summaries for corpus-level questions. Expensive; know why before adopting. |
| [GraphRAG repo](https://github.com/microsoft/graphrag) | `[tool]` | Reference implementation. |
| [LightRAG](https://github.com/HKUDS/LightRAG) + [paper](https://arxiv.org/abs/2410.05779) | `[tool]` | Incremental, far cheaper graph RAG. The pragmatic option if we go graph. `[dated]` |
| [LLM-empowered KG construction: a survey](https://arxiv.org/abs/2510.20345) | `[paper]` | Current map of extraction → fusion → validation. |
| [Neo4j LLM Knowledge Graph Builder](https://neo4j.com/labs/genai-ecosystem/llm-graph-builder/) | `[tool]` | Useful to play with even if we stay relational + JSON. |

**Decision to keep open (ADR-004):** relational + JSON for as long as possible. A graph database is a real operational burden; adopt it only when a query you actually need is impossible without one.

---

## 16 · Second-brain methodology

> Phase 5. The human half. Ignoring this produces a technically correct store nobody uses.

| Resource | Type | Why this one |
|---|---|---|
| [How to Take Smart Notes](https://takesmartnotes.com/) — Ahrens | `[book]` | The canonical modern Zettelkasten text. Atomic notes, links over folders, writing as thinking. |
| [zettelkasten.de](https://zettelkasten.de/) | `[ref]` | Deep free archive on method and failure modes. |
| [PARA method](https://fortelabs.com/blog/para/) — Forte | `[ref]` | Organise by actionability, not topic. Directly shapes our projects/areas modelling. |
| [Building a Second Brain](https://www.buildingasecondbrain.com/) — Forte | `[book]` | The CODE workflow — Capture, Organise, Distil, Express. |
| [Andy Matuschak's notes](https://notes.andymatuschak.org/) | `[ref]` | A working evergreen-note system, published. The best existing demonstration of the idea. |

**Why this belongs in a technical repo:** our knowledge model is a machine-readable Zettelkasten with provenance. The link-density and atomicity arguments are load-bearing design input, not productivity advice.

---

## 17 · Obsidian integration

> Phase 5. Obsidian is an interface, never the brain.

| Resource | Type | Why this one |
|---|---|---|
| [Obsidian developer docs](https://docs.obsidian.md/) | `[docs]` | Plugin API, vault format, metadata cache. |
| [Local REST API plugin](https://github.com/coddingtonbear/obsidian-local-rest-api) | `[tool]` | HTTP access to the vault — read, write, and patch by heading or block reference. Our likely integration point. |
| [API docs for that plugin](https://coddingtonbear.github.io/obsidian-local-rest-api/) | `[docs]` | Interactive endpoint reference. |
| [obsidian-cli-rest](https://github.com/dsebastien/obsidian-cli-rest) | `[tool]` | Alternative exposing Obsidian CLI commands over HTTP. Compare before committing. |
| [Obsidian frontmatter / properties](https://help.obsidian.md/Editing+and+formatting/Properties) | `[docs]` | YAML frontmatter is how our provenance survives in Markdown. |
| [Dataview](https://blacksmithgu.github.io/obsidian-dataview/) | `[tool]` | Query notes as a database from inside Obsidian. Cheap way to browse knowledge before we build any UI. |

**Rule:** plain Markdown + YAML frontmatter. No plugin-specific syntax in generated notes. The vault must remain readable if Obsidian disappears.

---

## 18 · Recommender systems

> Phase 6.

| Resource | Type | Why this one |
|---|---|---|
| [Recommender Systems: The Textbook](https://link.springer.com/book/10.1007/978-3-319-29659-3) — Aggarwal | `[book]` | Comprehensive. Chapters on content-based filtering and evaluation are the relevant ones for us. |
| [Recommender Systems Handbook](https://link.springer.com/book/10.1007/978-1-0716-2197-4) — Ricci et al. | `[book]` | Broader reference including cold-start and evaluation methodology. |
| [recommender-systems.com book list](https://recommender-systems.com/study-learn/books/) | `[ref]` | Curated survey of what's worth reading in the field. |
| [A Survey on Practical Applications of Multi-Armed and Contextual Bandits](https://arxiv.org/abs/1904.10040) | `[paper]` | Our 70/20/10 exploration mix is a bandit problem in disguise. |
| [Exploration in Recommender Systems](https://arxiv.org/abs/2109.03858) | `[paper]` | Why pure exploitation degrades long-term usefulness. Core to our attention argument. |
| [Beyond accuracy: evaluating recommender systems](https://dl.acm.org/doi/10.1145/2043932.2043955) | `[paper]` | Novelty, diversity, serendipity — precisely the metrics we care about over raw accuracy. |

**Our twist:** we have exactly one user and no collaborative signal. This is pure content-based ranking against a personal knowledge model, so the cold-start and diversity literature matters far more than the matrix-factorisation literature.

---

## 19 · Evaluation

> Begins Phase 2, systematised Phase 8. The discipline that makes this a data-science project.

| Resource | Type | Why this one |
|---|---|---|
| [RAGAS](https://docs.ragas.io/) + [paper](https://arxiv.org/abs/2309.15217) | `[tool]` | Reference-free RAG metrics — faithfulness, answer relevance, context precision/recall. |
| [DeepEval](https://deepeval.com/) | `[tool]` | Pytest-style LLM evaluation, broadest metric library, component-level tracing. |
| [TruLens](https://www.trulens.org/) | `[tool]` | Feedback functions plus OTel tracing. Strong if evaluation and monitoring should share a pipeline. |
| [promptfoo](https://www.promptfoo.dev/) | `[tool]` | Config-driven prompt/model comparison. The lightest way to start A/B testing. |
| [trec_eval](https://github.com/usnistgov/trec_eval) | `[tool]` | The reference IR metric implementation. Sanity-check your own Recall@K against it. |
| [ir_measures](https://ir-measur.es/) | `[tool]` | Python-friendly IR metrics with consistent definitions. Removes an entire class of bug. |
| [Evaluating LLM systems](https://www.anthropic.com/engineering/evaluating-ai-systems) — Anthropic | `[ref]` | Practical guidance on building evals that mean something. |

**Do this early:** hand-build 10–20 research questions with known-good papers before you automate anything. A small honest eval set beats a large generated one, and it is the only thing that makes later phase transitions defensible.

---

## 20 · Citation, grounding & hallucination

> Phase 5 and 8. For a research tool, a fabricated citation is the worst possible failure.

| Resource | Type | Why this one |
|---|---|---|
| [Survey of Hallucination in LLMs](https://arxiv.org/abs/2311.05232) | `[paper]` | Taxonomy of failure modes. Know which kinds your system can produce. |
| [Enabling LLMs to Generate Text with Citations (ALCE)](https://arxiv.org/abs/2305.14627) | `[paper]` | Benchmark and metrics for citation quality. Directly reusable. |
| [FActScore](https://arxiv.org/abs/2305.14251) | `[paper]` | Decompose output into atomic facts, verify each. The right granularity for claim extraction. |
| [SelfCheckGPT](https://arxiv.org/abs/2303.08896) | `[paper]` | Sampling-based hallucination detection without external resources. |
| [CiteCheck](https://arxiv.org/abs/2502.10881) | `[paper]` | Citation-faithfulness detection — does the cited source actually support the claim? |
| [Attributed QA](https://arxiv.org/abs/2212.08037) | `[paper]` | Formalises "is this answer actually supported by its attribution". |

**Hard rule for this system:** every stored claim resolves to a real DOI/arXiv ID *and* a verifiable span. Verify the identifier against the source API, not just the model's assertion.

---

## 21 · Observability

> Phase 4 onward, retrofitted early is far cheaper than added late.

| Resource | Type | Why this one |
|---|---|---|
| [OpenTelemetry GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) | `[docs]` | The vendor-neutral standard for LLM spans. Instrument to this and stay portable. |
| [Langfuse](https://langfuse.com/docs) | `[tool]` | Open source, self-hostable, OTel-compatible. Best fit for our free-and-local principle. |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | `[tool]` | OTel-native, strong RAG-debugging views, runs locally. |
| [LangSmith](https://docs.smith.langchain.com/) | `[docs]` | Best experience *if* we stay on LangChain. Note the lock-in. |
| [OpenTelemetry Python](https://opentelemetry.io/docs/languages/python/) | `[docs]` | The underlying instrumentation, useful beyond LLM calls. |

**Trace from Phase 1 if you can.** "Why did it pick that paper, what did it cost, where did the 30 seconds go" is unanswerable retroactively.

---

## 22 · Fine-tuning — LoRA / QLoRA

> Phase 9 only, and only against a failure mode Phase 8 proved exists.

| Resource | Type | Why this one |
|---|---|---|
| [LoRA](https://arxiv.org/abs/2106.09685) | `[paper]` | The original low-rank adaptation paper. Short and readable. |
| [QLoRA](https://arxiv.org/abs/2305.14314) | `[paper]` | 4-bit base + LoRA adapters. Why a 7B fine-tune fits on consumer hardware. |
| [Hugging Face PEFT](https://huggingface.co/docs/peft) | `[docs]` | The library. Covers LoRA, DoRA, and friends. |
| [TRL](https://huggingface.co/docs/trl) | `[docs]` | SFT and preference-training trainers in one place. |
| [Unsloth](https://github.com/unslothai/unsloth) | `[tool]` | Substantially faster/leaner fine-tuning on one consumer GPU. Free notebooks included. |
| [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | `[tool]` | YAML-driven pipelines — reproducible runs, which matters for an experiment. |
| [DoRA](https://arxiv.org/abs/2402.09353) | `[paper]` | Magnitude/direction decomposition; often better convergence. One flag in PEFT. `[dated]` |
| [Practical tips for fine-tuning](https://magazine.sebastianraschka.com/p/practical-tips-for-finetuning-llms) — Raschka | `[ref]` | Honest, experiment-backed guidance on rank, alpha, and learning rates. |

**The finding that matters most:** ~500 clean examples beat 5,000 noisy ones. Our vault *is* the dataset — which is the actual reason this phase comes last.

---

## 23 · Local inference

> Phase 2 onward, for lightweight and repetitive work only.

| Resource | Type | Why this one |
|---|---|---|
| [Ollama](https://ollama.com/) + [docs](https://github.com/ollama/ollama/tree/main/docs) | `[tool]` | Simplest local model runner. Its REST API is trivial to call from Python or n8n. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | `[tool]` | What sits underneath. Read the quantization docs to understand the speed/quality dial. |
| [Quantization guide](https://huggingface.co/docs/transformers/quantization/overview) | `[docs]` | Explains why a "slow" local model is often just badly quantized for the hardware. |
| [vLLM](https://docs.vllm.ai/) | `[docs]` | If local inference ever needs throughput rather than convenience. |

**Diagnosis for "Ollama was too slow":** it is almost always model size × quantization × CPU-only inference. The fix is a smaller quantized model for narrow tasks — not abandoning local inference, and not using it for hard reasoning.

---

## 24 · Production engineering

> Phase 10.

| Resource | Type | Why this one |
|---|---|---|
| [FastAPI docs](https://fastapi.tiangolo.com/) | `[docs]` | Read *Bigger Applications* and *Dependencies* before structuring the service. |
| [ARQ](https://arq-docs.helpmanual.io/) | `[docs]` | Async-native Redis job queue. The natural fit for an async FastAPI app. |
| [Celery](https://docs.celeryq.dev/) | `[docs]` | Heavier, sync-oriented, but the right answer for large distributed pipelines. |
| [Docker Compose docs](https://docs.docker.com/compose/) | `[docs]` | We already use it; learn healthchecks, profiles, and named volumes properly. |
| [The Twelve-Factor App](https://12factor.net/) | `[ref]` | Old, still correct. Config in environment, stateless processes, disposability. |
| [Prometheus](https://prometheus.io/docs/introduction/overview/) | `[docs]` | Metrics layer beneath the LLM-specific tracing. |

---

## 25 · Python craft & tooling

> All phases. Good tooling makes the collaboration work.

| Resource | Type | Why this one |
|---|---|---|
| [uv](https://docs.astral.sh/uv/) | `[tool]` | Environments, dependencies, locking, running — one fast tool. Guarantees identical envs across machines. |
| [Ruff](https://docs.astral.sh/ruff/) | `[tool]` | Lint + format in one binary. Removes all style argument from code review. |
| [pytest](https://docs.pytest.org/) | `[docs]` | Fixtures and parametrisation are what make an evaluation harness pleasant. |
| [pyproject.toml / PEP 621](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) | `[docs]` | One config file for the whole toolchain. |
| [mypy](https://mypy.readthedocs.io/) | `[docs]` | Types on the knowledge schema catch a whole class of bug before runtime. |
| [httpx](https://www.python-httpx.org/) | `[docs]` | Async HTTP. Replaces every n8n HTTP node in Phase 2. |
| [Architecture Patterns with Python](https://www.cosmicpython.com/) | `[book]` | Free online. Repository and service-layer patterns — directly applicable to the knowledge core. |

---

## 26 · Git & collaboration

> All phases. See also [collaboration.md](collaboration.md) for this project's specific rules.

| Resource | Type | Why this one |
|---|---|---|
| [Pro Git](https://git-scm.com/book/en/v2) | `[book]` | Free. Chapters 2, 3, 5 cover everything two people need. |
| [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow) | `[docs]` | The branch-and-PR model we use. Short. |
| [Learn Git Branching](https://learngitbranching.js.org/) | `[course]` | Visual, interactive. The fastest way to make branching click for a newcomer. |
| [Conventional Commits](https://www.conventionalcommits.org/) | `[ref]` | Optional, but makes history skimmable. Decide together, then be consistent. |
| [ADR GitHub organisation](https://adr.github.io/) | `[ref]` | Formats and tooling for decision records. |
| [Oh Shit, Git!?!](https://ohshitgit.com/) | `[ref]` | Plain-language recovery from the common disasters. Genuinely useful to hand a beginner. |

---

## 27 · Teaching track — a suggested order

For onboarding a collaborator who is learning alongside the build. Roughly one item per week; each ends with something that runs.

| # | Do this | Then build |
|---|---|---|
| 1 | [Learn Git Branching](https://learngitbranching.js.org/) + [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow) | Clone the repo, make a docs PR, get it reviewed |
| 2 | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners), lessons 1–6 | Call an LLM API from a script; make it return JSON |
| 3 | [n8n AI workflow tutorial](https://docs.n8n.io/advanced-ai/intro-tutorial/) | Own one node of the Phase-1 workflow end to end |
| 4 | [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) + [tokenizer playground](https://tiktokenizer.vercel.app/) | Explain to the other person why context windows and cost are linked |
| 5 | [Embeddings](https://www.pinecone.io/learn/vector-embeddings/) + [Qdrant Essentials](https://qdrant.tech/course/essentials/) | Embed 50 abstracts, run similarity search, inspect what comes back wrong |
| 6 | [Chunking strategies](https://www.pinecone.io/learn/chunking-strategies/) | Chunk the same paper three ways, compare retrieval |
| 7 | [RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch) | Own an ingestion or retrieval module in Phase 2 |
| 8 | [IR book](https://nlp.stanford.edu/IR-book/) ch. 8 — evaluation | Write the Recall@K implementation for our eval harness |
| 9 | [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) | Argue for or against agents for one specific part of our pipeline |
| 10 | [HF Agents Course](https://huggingface.co/learn/agents-course) | Build and evaluate one agent tool |

**Teaching principle for this project:** never introduce a tool before the problem it solves has been felt. n8n before Python so orchestration is visible; raw Python before LangChain so the abstraction has meaning; a fixed pipeline before an agent so autonomy has a baseline to beat.

---

## Maintaining this file

Entries marked `[dated]` are time-sensitive — leaderboards, framework comparisons, model recommendations. Re-verify at the start of the phase that needs them.

When a resource genuinely changes how we build something, that is not a link update. That is an [ADR](decisions/).
