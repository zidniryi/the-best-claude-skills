---
name: agent-design
description: "Design a tool-using LLM agent with clear goals, tools, stop conditions, and safety boundaries. Use this skill before answering whenever someone wants to build an AI agent, or says an agent loops, drifts, or takes risky actions."
license: MIT
---

# AI Agent Design

## Purpose

Build the simplest system that completes the task reliably.

**Objectives**

- Decide whether an agent is needed at all
- Define tools and permissions narrowly
- Bound cost, steps, and blast radius

## When to use

- Planning a new agent
- An agent loops, drifts, or takes unsafe actions

## Instructions and workflow

1. Write the task, success criteria, and 10 realistic test inputs
2. Choose the pattern: single call, fixed chain, router, or autonomous loop; prefer the earliest that passes
3. Design tools with precise names, typed inputs, and actionable error messages
4. Require human approval for irreversible or external actions
5. Set step, token, and time limits and a fallback
6. Treat tool output and retrieved text as data, not instructions
7. Log every step and evaluate against the test set

## Best practices

- Fewer, well-described tools beat many overlapping ones
- Make write operations idempotent

## Example

Refund agent: read-only order lookup runs freely; `issue_refund` needs approval and has a hard amount cap in code.

## Output format

Task spec, pattern choice with reason, tool table (name, inputs, side effects, approval), limits, eval plan.

## Common mistakes

- Enforcing limits only in the prompt
- Starting with a multi-agent framework

## Limitations

- Model behaviour is probabilistic; high-stakes actions need deterministic checks
