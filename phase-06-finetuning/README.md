# Phase 6 — Fine-tuning (LoRA / QLoRA)

> Status: Not started

## Prerequisite

Evaluation has identified specific failure modes AND you have 500+ training examples.

## Objective

Fine-tune a local model for specific tasks where the base model falls short. Compare: base LLM vs RAG + prompting vs RAG + LoRA vs RAG + QLoRA.

## Structure

```
phase-06-finetuning/
├── datasets/           # Curated training data from knowledge base
├── training/           # Training scripts and configs
└── evaluation/         # Comparison benchmarks
```
