---
name: multi-agent-orchestration
description: "Split work across multiple agents with clear contracts, isolation, and verification. Use this skill before answering whenever someone wants several agents working in parallel or one agent checking another."
license: MIT
---

# Multi-Agent Orchestration

## Purpose

Add agents only where parallelism or independence pays for the overhead.

**Objectives**

- Self-contained briefs
- No conflicting writes
- Verified results

## When to use

- Wide research, large independent migrations, author plus reviewer setups
- Not for: tightly coupled steps

## Instructions and workflow

1. Draw the dependency graph; parallelize only independent nodes
2. Choose orchestrator-worker, pipeline, or reviewer pattern
3. Brief each worker: goal, inputs, boundaries, output schema, done criteria
4. Assign disjoint files or resources
5. Verify worker claims before merging
6. Set budgets and a failure policy

## Best practices

- Return structured summaries, not transcripts

## Example

Audit 30 microservices: one worker per service with the same report schema, then one agent merges and spot-checks.

## Output format

Task graph, one brief per worker, merge and verification plan.

## Common mistakes

- Workers sharing hidden assumptions
- Trusting "done" without checking

## Limitations

- Token cost grows with each agent; coordination errors compound
