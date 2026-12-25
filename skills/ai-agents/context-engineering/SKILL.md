---
name: context-engineering
description: "Decide what information an agent sees, when, and how much, to keep long tasks accurate. Use this skill before answering whenever someone says an agent loses track, runs out of context, or costs too many tokens."
license: MIT
---

# Context Engineering

## Purpose

The right information at the right time.

**Objectives**

- Small stable instructions
- Load details on demand
- Durable notes

## When to use

- Long-running agents
- High token cost

## Instructions and workflow

1. Measure what fills the context
2. Move rarely used detail into files or retrieval
3. Trim tool output
4. Summarize finished phases and keep decisions
5. Test recall after compaction

## Best practices

- Pointers beat copies

## Example

Return the 20 matching lines, not the whole log.

## Output format

Context budget table and changes.

## Common mistakes

- Stuffing everything into the system prompt

## Limitations

- Summaries can lose detail
