# Learning Guide: Phase 4 — Agent Systems

## What You're Learning

Capabilities, tools, state, and controlled autonomy.

## Key Concepts

- **Agent architectures** — ReAct, plan-and-execute, tool-use agents
- **Tool calling** — LLM function calling, tool descriptions, parameter validation
- **State management** — Tracking research session state across many steps
- **Human-in-the-loop** — When to ask for approval vs. proceed autonomously
- **Agent evaluation** — Did it choose the right tool? Did it waste calls?
- **Cost control** — Budget limits per session, model routing per task

## Important Principle

Start with a single agent + multiple tools. Only introduce multiple agents if evaluation shows the single agent can't handle the task complexity. Don't build 5 agents because you can.

## Resources

- [LangGraph agent tutorial](https://langchain-ai.github.io/langgraph/tutorials/)
- [ReAct paper](https://arxiv.org/abs/2210.03629)
- [Anthropic tool use documentation](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)

## Gate to Phase 5

The agent system demonstrably improves research quality or efficiency compared to the fixed pipeline.
