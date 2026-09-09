# Learning Guide: Phase 3 — LangChain / LangGraph

## What You're Learning

Framework abstractions — after understanding what they abstract.

## Key Concepts

- **Document loaders** — LangChain's abstraction for ingestion (you already built this manually)
- **Text splitters** — Framework chunking (you already built this)
- **Embeddings interface** — Unified embedding API
- **Vector stores** — Unified vector DB interface
- **Retrievers** — Abstracted retrieval with built-in strategies
- **Tools and tool calling** — Giving the LLM access to functions
- **Chains** — Sequential LLM operations
- **Agents** — LLMs that decide which tools to use
- **LangGraph** — Stateful, graph-based orchestration with branching and loops

## Why LangGraph Matters for This Project

Your research workflow genuinely has:

- **State** — what's been searched, found, analyzed
- **Branching** — relevant results go one way, poor results trigger re-search
- **Loops** — retry with reformulated queries
- **Multiple decision points** — which tool to use, when to stop, when to ask the human
- **Long-running processes** — a deep research session spans many steps

This isn't "using LangGraph because it's trendy." It's using it because the application requires stateful orchestration.

## Resources

- [LangChain documentation](https://python.langchain.com/)
- [LangGraph documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain RAG tutorial](https://python.langchain.com/docs/tutorials/rag/)

## Gate to Phase 4

Evaluation shows the framework version matches or exceeds raw Python, AND you can identify specific limitations that more sophisticated agent capabilities would address.
