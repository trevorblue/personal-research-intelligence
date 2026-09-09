# Agent Design

> Capabilities, Tools, State and Controlled Autonomy — not "let's build 5 agents."

## Design Philosophy

We do NOT pre-commit to a specific number of agents. We design **capabilities** that can be composed. Whether those become separate agents, one agent with specialized tools, or a graph of nodes — experiments determine that.

## Capabilities

The system needs these capabilities regardless of how they're implemented:

| Capability | What It Does |
|-----------|-------------|
| **Research planning** | Decompose a research question into sub-questions and a search strategy |
| **Search** | Query arXiv, Semantic Scholar, Google Scholar, web, RSS feeds |
| **Retrieval** | Fetch and extract text from PDFs, web pages, repositories |
| **Document analysis** | Read, chunk, extract claims/methods/results/limitations |
| **Critique** | Challenge conclusions, check for unsupported claims, identify limitations |
| **Synthesis** | Compare across papers, identify patterns, produce research reports |
| **Knowledge management** | Store, connect, verify, update knowledge in the second brain |
| **Recommendation** | Monitor research landscape, score novelty/relevance, produce notifications |
| **Explanation** | Explain concepts based on user's existing knowledge level |
| **Build assistance** | Retrieve knowledge, produce project specs, scaffold code |
| **Evaluation** | Measure retrieval quality, answer faithfulness, recommendation utility |

## Implementation Approach

Start with the simplest thing that works. Add complexity only when evaluation justifies it.

**Phase 1–2 (n8n / Python):** Sequential workflow. No agents. Just functions calling functions.

**Phase 3 (LangChain):** Chains with tool use. Possibly a single agent with multiple tools.

**Phase 4 (LangGraph):** Stateful graph with branching and loops. This is where agent-like behavior first makes sense — because the research workflow genuinely has state, branching, retry logic, and human approval points.

**Phase 5+ (if needed):** Multiple specialized agents. Only if evaluation shows a single agent can't handle the complexity. Could look like:

```
         Research Planner
                │
      ┌─────────┼─────────┐
      ▼         ▼         ▼
  Researcher Researcher Researcher
      │         │         │
      └─────────┼─────────┘
                ▼
              Analyst
                │
                ▼
              Critic
                │
                ▼
           Synthesizer
```

Or it could look like:

```
One reasoning agent
    +
specialized tools (search, analyze, critique, store)
    +
state management
    +
verification steps
```

**We let the system tell us which is better.**

## State Management

The research workflow is inherently stateful. An agent needs to track:

- Current research question and sub-questions
- Which sources have been searched
- Which documents have been retrieved
- Which have been analyzed
- What claims have been extracted so far
- What gaps remain
- Whether the human has approved intermediate results
- Cost and token budget consumed so far

This is why LangGraph becomes relevant — not because it's trendy, but because the application genuinely requires state, branching, and loops.

## Tool Inventory

Tools the agent system will need access to (built progressively):

| Tool | Purpose | Phase |
|------|---------|-------|
| arXiv API | Search academic papers | 1 |
| Semantic Scholar API | Search + citation graph | 1 |
| Web search | General web research | 1 |
| PDF extractor | Extract text from papers | 1 |
| Embedding model | Generate embeddings | 2 |
| Vector DB client | Store/query embeddings | 2 |
| Structured DB client | Store/query metadata | 2 |
| Obsidian writer | Create/update knowledge notes | 5 |
| Notification sender | Telegram/email/webhook | 6 |
| Code scaffolder | Generate project structure | 7 |
| Evaluation runner | Run retrieval/answer quality metrics | 8 |

## Permission Levels

Agents have controlled authority. Higher-risk actions require explicit human approval.

| Level | Allowed Actions | Approval |
|-------|----------------|----------|
| L1 | Read knowledge, search, retrieve | Automatic |
| L2 | Suggest changes, propose knowledge | Automatic |
| L3 | Create files, write notes | Notify user |
| L4 | Modify existing knowledge, update repository | Require approval |
| L5 | Run commands, execute tests | Require approval |
| L6 | Deploy, publish | Require explicit approval |

## When the Agent Should NOT Act

The system must know when to stay quiet. Not every discovered paper deserves a notification. Not every extracted claim deserves storage.

Decision criteria:

- **Relevance threshold** — Is this actually related to the user's interests?
- **Novelty check** — Is this new information, or a restatement of something already known?
- **Importance filter** — Is this significant enough to warrant attention?
- **Attention budget** — Has the user already been interrupted enough today?
- **Confidence floor** — Is the extraction confident enough to store?

## Retry and Fallback

For search/retrieval operations:

```
Search attempt
    │
    ├── Results relevant? → Continue
    │
    └── Results poor?
         │
         ├── Reformulate query → Retry (max 2-3 times)
         │
         └── Still poor → Report "insufficient results" honestly
```

The agent should never hallucinate sources because it couldn't find good ones.

## Design Decisions Still Open

- [ ] Exact LangGraph state schema (Phase 4)
- [ ] Whether multi-agent is needed or single agent + tools suffices
- [ ] Human-in-the-loop UX (how approvals are presented and captured)
- [ ] Cost budgets per research session
- [ ] How to handle long-running research (hours/days)
