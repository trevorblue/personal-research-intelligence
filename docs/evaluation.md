# Evaluation Framework

> "Version N improved retrieval recall by X and reduced unsupported claims by Y" — not "it feels better."

## Why Evaluation Is Non-Negotiable

You can build a very impressive-looking RAG system that is actually terrible. Without evaluation, every architecture change is based on vibes. With evaluation, this becomes a data science project.

## What to Measure

### 1. Retrieval Quality

Does the system find the right documents?

| Metric | What It Measures |
|--------|-----------------|
| Recall@K | Of all relevant documents, what fraction did we retrieve in top K? |
| Precision@K | Of the K documents retrieved, what fraction are relevant? |
| MRR (Mean Reciprocal Rank) | How high is the first relevant document ranked? |
| nDCG (Normalized Discounted Cumulative Gain) | Are better documents ranked higher? |

### 2. RAG Answer Quality

Does the system produce trustworthy answers?

| Metric | What It Measures |
|--------|-----------------|
| Faithfulness | Does the answer follow from the retrieved context (no hallucination)? |
| Answer relevance | Does the answer address the question? |
| Context relevance | Is the retrieved context actually relevant to the question? |
| Citation correctness | Do citations point to the right source and section? |
| Completeness | Does the answer cover the key aspects of the question? |

### 3. Agent Performance

Does the agent make good decisions?

| Metric | What It Measures |
|--------|-----------------|
| Tool-selection accuracy | Did it choose the right tool for the task? |
| Unnecessary tool calls | How many wasted calls (cost + latency)? |
| Retrieval efficiency | How many searches to find relevant material? |
| Cost per session | Total API spend for a research session |
| Latency | End-to-end time from question to answer |

### 4. Research Quality

Is this actually good research assistance?

| Metric | What It Measures |
|--------|-----------------|
| Paper identification | Does it find the same important papers a human researcher finds? |
| Gap identification | Does it identify research gaps that actually exist? |
| Claim extraction accuracy | Are extracted claims faithful to the source? |
| Comparison quality | Does it meaningfully compare papers, not just list them? |

### 5. Recommendation Quality

Are proactive suggestions useful?

| Metric | What It Measures |
|--------|-----------------|
| Precision | What fraction of recommendations were useful? |
| Novelty | Does it surface things the user wouldn't have found alone? |
| Diversity | Does it explore beyond the user's existing interests? |
| Knowledge-gap detection | Does it correctly identify what the user doesn't know? |
| User engagement | Click-through, save rate, feedback scores |

### 6. Knowledge Quality

Is the second brain trustworthy?

| Metric | What It Measures |
|--------|-----------------|
| Provenance completeness | Can every claim trace back to a source? |
| Temporal accuracy | Does it correctly track when claims were made/challenged/revised? |
| Connection quality | Are knowledge graph links meaningful? |
| Stale knowledge detection | Does it identify outdated information? |

## Evaluation Dataset

Build a benchmark of research questions with known answers:

```yaml
- question: "What approaches exist for detecting AI-generated text?"
  expected_papers:
    - "DetectGPT (Mitchell et al., 2023)"
    - "Watermarking LLMs (Kirchenbauer et al., 2023)"
    - ...
  expected_claims:
    - "Perplexity-based detection loses accuracy on newer models"
    - "Watermarking requires control of the generation process"
  expected_answer_contains:
    - discussion of statistical methods
    - discussion of classifier-based methods
    - discussion of watermarking
    - known limitations
  expected_gaps:
    - "Cross-model generalization remains unsolved"
```

Start small (10–20 questions). Grow over time.

## When to Evaluate

- **Every phase transition:** Compare new version against previous
- **Every major architecture change:** Measure before and after
- **Periodically:** Monthly check on recommendation quality
- **On failure:** When you notice a bad answer, add it to the evaluation set

## Tools

Start simple. Upgrade as needed.

| Phase | Evaluation approach |
|-------|-------------------|
| 1–2 | Manual review + basic Python metrics |
| 3–4 | Automated evaluation scripts |
| 5+ | RAGAS, custom benchmark suite |
| 8 | Full evaluation pipeline with A/B testing |
