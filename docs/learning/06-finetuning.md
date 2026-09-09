# Learning Guide: Phase 9 — Fine-tuning (LoRA / QLoRA)

## Prerequisites

This phase exists ONLY after:

1. Evaluation has identified specific failure modes in the base model
2. You have collected 500+ examples of desired behavior
3. You have baseline metrics to compare against

## What You're Learning

- **LoRA** — Low-Rank Adaptation: adding small trainable matrices to a frozen model
- **QLoRA** — Quantized LoRA: fine-tuning with 4-bit quantization for memory efficiency
- **Training data curation** — from your accumulated knowledge base
- **Experiment design** — base LLM vs. RAG + prompting vs. RAG + LoRA vs. RAG + QLoRA

## Example Use Case

Suppose evaluation reveals: the base model consistently produces poor structured extraction from research papers.

You collect training pairs:

```
Input: [paper section text]
Output: [desired structured representation]
```

Then you test whether fine-tuning actually improves extraction quality. This is a legitimate ML experiment.

## Base Models to Consider

- Mistral 7B
- Llama 3.1 8B
- (Evaluate at the time — the landscape changes fast)

## Resources

- [QLoRA paper](https://arxiv.org/abs/2305.14314)
- [Hugging Face PEFT documentation](https://huggingface.co/docs/peft)
- [Unsloth](https://github.com/unslothai/unsloth) — efficient fine-tuning

## Gate

Fine-tuned model demonstrably outperforms base model + prompting on your specific failure mode, measured on held-out evaluation data.
