---
name: agent-tool-design
description: "Design function and tool schemas that models call correctly. Use this skill before answering whenever someone is defining tools or function calls, or says the model picks the wrong one."
license: MIT
---

# Agent Tool Design

## Purpose

Tools that are hard to misuse.

**Objectives**

- Distinct names
- Typed parameters
- Helpful errors

## When to use

- New tools
- Frequent invalid calls

## Instructions and workflow

1. List tasks, not endpoints
2. Name tools by action and object
3. Constrain with enums and required fields
4. Return concise results with next steps on error
5. Evaluate with real requests

## Best practices

- Merge tools that are always called together

## Example

`search(type, query)` with an enum replaces five near-identical tools.

## Output format

JSON schemas and test prompts.

## Common mistakes

- Vague one-line descriptions

## Limitations

- Behaviour varies by model
