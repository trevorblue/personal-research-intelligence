# Learning Guide: Phase 2 — RAG from First Principles

## What You're Learning

Remove n8n. Build the entire RAG pipeline yourself in Python. No LangChain. No frameworks.

## Why This Phase Exists

This is the most important learning phase. You understand what n8n was hiding. You understand every component at the code level.

## Key Concepts

- **Document ingestion** — fetching, parsing, cleaning research papers
- **Chunking strategies** — fixed-size, sentence-based, semantic, recursive
- **Embedding models** — Sentence Transformers, model selection, dimensionality
- **Vector operations** — cosine similarity, dot product, approximate nearest neighbors
- **Retrieval strategies** — top-k, MMR (maximal marginal relevance), hybrid search
- **Reranking** — cross-encoder reranking for better precision
- **Context construction** — assembling retrieved chunks into an LLM prompt
- **Structured output** — parsing LLM responses into reliable data structures
- **Evaluation** — measuring retrieval quality and answer faithfulness

## Project Structure

```
phase-02-rag/
├── ingestion/          # Document fetching and parsing
│   ├── arxiv.py        # arXiv API client
│   ├── pdf_parser.py   # PDF text extraction
│   └── cleaner.py      # Text cleaning
├── embeddings/         # Embedding generation
│   ├── model.py        # Sentence Transformer wrapper
│   └── chunker.py      # Chunking strategies
├── retrieval/          # Search and retrieval
│   ├── vector_store.py # Qdrant client wrapper
│   ├── retriever.py    # Retrieval logic
│   └── reranker.py     # Cross-encoder reranking
├── llm/                # LLM interaction
│   ├── client.py       # API client (Claude/OpenAI)
│   ├── prompts.py      # Prompt templates
│   └── parser.py       # Structured output parsing
├── evaluation/         # Quality measurement
│   ├── metrics.py      # Recall@K, Precision@K, MRR, etc.
│   └── benchmark.py    # Evaluation runner
├── main.py             # Pipeline orchestration
└── README.md
```

## Resources

- [Sentence Transformers](https://www.sbert.net/) — local embedding models
- [Qdrant Python client](https://qdrant.tech/documentation/quick-start/)
- [PyMuPDF](https://pymupdf.readthedocs.io/) — PDF parsing
- [RAGAS](https://docs.ragas.io/) — RAG evaluation framework (reference, not dependency)

## What You Should Understand Afterwards

- Every component of a RAG pipeline and WHY it exists
- Why retrieval quality matters more than LLM quality
- How chunking strategy affects everything downstream
- How to measure whether your system is actually working
- What "garbage in, garbage out" means for RAG

## Gate to Phase 3

You can explain every component of your RAG pipeline, why you made each design choice, and have baseline evaluation metrics established.
