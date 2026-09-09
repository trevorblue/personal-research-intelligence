# Learning Guide: Phase 0 — Architecture

## What You're Learning

Before touching any framework, understand the components of the system you're building.

## Key Concepts

### RAG (Retrieval-Augmented Generation)

Not a product. A pattern:

```
Question → Retrieve relevant documents → Feed to LLM → Answer grounded in evidence
```

RAG is one subsystem of our project, not the project itself.

### Embeddings

A way to represent text as a vector (list of numbers) such that semantically similar text has similar vectors.

```
"machine learning" → [0.12, -0.34, 0.56, ...]
"deep learning"    → [0.11, -0.31, 0.58, ...]  ← similar
"cooking recipes"  → [-0.45, 0.72, -0.11, ...] ← different
```

### Vector Database

A database optimized for storing and searching vectors by similarity. Instead of SQL `WHERE` clauses, you ask: "Find me the 10 most similar vectors to this one."

### Chunking

Documents are too long to embed as a single vector. Chunking splits them into smaller pieces. The strategy matters enormously — bad chunks → bad retrieval → bad answers.

### Knowledge Graph

A graph where nodes are concepts/entities and edges are relationships. Different from a vector DB: it captures structure and connections, not just similarity.

### Agent

An LLM that can use tools (search, calculate, store) and make decisions about which tool to use based on the task.

### State

Information that persists across steps of a workflow. A research session has state: what's been searched, what's been found, what remains.

## Resources

- [Retrieval-Augmented Generation (original paper)](https://arxiv.org/abs/2005.11401)
- [Sentence Transformers documentation](https://www.sbert.net/)
- [Qdrant documentation](https://qdrant.tech/documentation/)
- [LangGraph documentation](https://langchain-ai.github.io/langgraph/)
- [arXiv API documentation](https://info.arxiv.org/help/api/index.html)
- [Semantic Scholar API](https://api.semanticscholar.org/)

## Exercise

Before building anything, draw the full flow of a research query:

1. User asks a question
2. What happens at each step?
3. What data flows between steps?
4. What decisions are made?
5. Where does knowledge get stored?
6. How does the system know if its answer was good?

If you can draw this clearly, you understand the architecture.
