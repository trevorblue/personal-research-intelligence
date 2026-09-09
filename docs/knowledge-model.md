# Knowledge Model

> The hardest problem in this system is not the AI. It's the knowledge model.

## Why This Matters

If you don't design the knowledge model early, the second brain becomes a huge pile of AI-generated summaries that looks intelligent but is difficult to trust.

A paper isn't just a chunk of text. Your system needs to distinguish:

- What the paper says
- What the AI thinks
- What you think
- What has been experimentally established
- What is merely a hypothesis

## The Knowledge Transformation Chain

Documents are evidence. The system reasons over structured knowledge, not raw text.

```
SOURCE
  ↓  (a journal, website, repository, person)
DOCUMENT
  ↓  (a specific paper, article, page)
EVIDENCE
  ↓  (a section, table, figure, code block)
CLAIM
  ↓  (an assertion the document makes)
INTERPRETATION
  ↓  (what the AI or you think the claim means)
KNOWLEDGE
  ↓  (verified, structured, connected)
RELATIONSHIP
  ↓  (how it connects to other knowledge)
INSIGHT / HYPOTHESIS
  ↓  (patterns, potential implications)
IDEA
  ↓  (something worth pursuing)
PROJECT
  ↓  (concrete plan to build or investigate)
EXPERIMENT
  ↓  (implementation and testing)
RESULT
  ↓  (what happened)
NEW KNOWLEDGE
  (feeds back into the system)
```

## Knowledge Types

Every piece of stored knowledge should be tagged:

| Tag | Meaning | Example |
|-----|---------|---------|
| `[FACT]` | Established, verified | "BERT has 110M parameters" |
| `[CLAIM]` | Asserted by a source, not independently verified | "Method X improves F1 by 7%" |
| `[INTERPRETATION]` | Someone's reading of evidence | "This suggests the model overfits to..." |
| `[HYPOTHESIS]` | Plausible but unconfirmed | "This approach might work for our use case" |
| `[QUESTION]` | Open question worth tracking | "Does this generalize across domains?" |
| `[IDEA]` | Actionable thought, not yet validated | "We could combine approach A with dataset B" |

## Trust Pipeline

Knowledge moves through trust levels:

```
UNVERIFIED
    ↓  (just discovered)
AI EXTRACTED
    ↓  (the AI pulled it from a source)
AI CROSS-CHECKED
    ↓  (the AI verified it against other sources)
HUMAN VERIFIED
    ↓  (you confirmed it)
TRUSTED KNOWLEDGE
```

## Provenance

Every important claim must be able to answer: **Where did this come from?**

```yaml
claim: "Method X improves F1 by 7% on dataset Y"
source:
  paper: "Paper ABC"
  authors: ["Author 1", "Author 2"]
  year: 2025
  doi: "10.xxxx/xxxxx"
location:
  section: "4.2 Results"
  table: "Table 3"
  page: 12
confidence: high
trust_level: ai_extracted
extracted_date: 2026-09-09
human_verified: false
notes: ""
```

This is critical when the second brain helps you build things:

**Bad:** "Use architecture X because it's better."

**Good:** "Architecture X was selected because Papers A, B, and C reported Y under conditions Z."

## Temporal Knowledge

Research changes over time. The system must track this.

```
2025: Paper A says X is true.
2026: Paper B challenges X.
2027: Paper C resolves the disagreement.
```

The second brain should not simply contain "X is true." It should understand:

```
X
├── supported by A (2025)
├── challenged by B (2026)
└── revised by C (2027) → current understanding: X holds under conditions Z only
```

## Personal Knowledge Model

The system doesn't only remember papers. It remembers **you**.

```
YOU
│
├── know
│    ├── PCA
│    ├── Random Forest
│    ├── regression
│    └── ... (grows over time)
│
├── learning
│    ├── RAG
│    ├── agents
│    └── QLoRA
│
├── interested_in
│    ├── AI-generated text detection
│    ├── research automation
│    └── ...
│
├── believe
│    └── (your positions on debated topics)
│
├── questions
│    └── (things you've asked but not resolved)
│
├── projects
│    └── (active and past, with decisions and results)
│
└── ideas
     └── (things worth exploring)
```

This enables:

- **Personalized explanation:** "You already understand gradient descent and loss functions, so the only new concept here is..."
- **Knowledge-gap detection:** "You've read extensively about RAG retrieval but very little about retrieval evaluation beyond Recall@K."
- **Learning path suggestions:** "Three recent papers use nDCG and calibration-based evaluation in ways related to your current project."

## Experiments and Decisions as Knowledge

The Build loop produces knowledge that must be captured:

```yaml
experiment:
  name: "Test Technique X on our dataset"
  motivation: "Paper A claimed 7% F1 improvement"
  source_claim: "claim-uuid-123"
  architecture: "X with modifications Y"
  dataset: "Our dataset Z"
  result: "0.73 F1 (baseline: 0.81 F1)"
  conclusion: "Technique X performs worse in this domain"
  rejected_approach: true
  reason: "High latency + poor generalization on small datasets"
  open_questions:
    - "Would it work with more training data?"
    - "Is the domain shift the problem?"
  date: 2026-10-15
```

Six months later: "Why didn't we use Technique X?" → The system can answer.

## Storage Layer Mapping

| What | Where | Why |
|------|-------|-----|
| Semantic search over all knowledge | Vector DB (Qdrant) | Fast similarity search for the agent |
| Metadata, provenance, relationships, experiments | Structured DB (SQLite/Postgres) | Queryable, relational |
| Human-readable notes, wikilinked graph | Obsidian vault (Markdown) | Browsable, editable by humans |
| Raw documents (PDFs, etc.) | File system / object store | Reference material |

## Design Decisions Still Open

These will be resolved during implementation:

- [ ] Exact schema for the structured DB
- [ ] Obsidian note template structure
- [ ] Embedding model choice (and re-embedding strategy when models improve)
- [ ] Chunking strategy for different document types
- [ ] How to handle figures, tables, and equations in papers
- [ ] How to represent and query the knowledge graph (standalone graph DB vs. relational + JSON)
- [ ] How to sync Obsidian ↔ Vector DB ↔ Structured DB
