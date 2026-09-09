# Phase 2 — Raw Python RAG

> Status: Not started

## Objective

Remove n8n. Rebuild the entire pipeline in Python with no frameworks. Understand every component at the code level.

## Structure

```
phase-02-rag/
├── ingestion/          # Document fetching and parsing
├── embeddings/         # Embedding generation and chunking
├── retrieval/          # Vector search and reranking
├── evaluation/         # Quality metrics
└── README.md
```

## Done When

- [ ] Full pipeline works in Python
- [ ] Evaluation metrics established (Recall@K, Precision@K at minimum)
- [ ] Compared against Phase 1 results
- [ ] You can explain every design choice
