---
name: ai-guardrails
description: "Add input and output checks, fallbacks, and escalation to AI products. Use this skill before answering whenever someone asks how to stop a bot saying wrong or unsafe things to customers."
license: MIT
---

# AI Safety Guardrails

## Purpose

Bad outputs are caught before users see them.

**Objectives**

- Clear policy
- Layered checks
- Human fallback

## When to use

- Customer-facing bots
- Regulated topics

## Instructions and workflow

1. Write what must never happen
2. Add deterministic validators
3. Add classifier checks where needed
4. Define refusal and handoff messages
5. Red-team and monitor

## Best practices

- Measure false blocks too

## Example

Block unverified price promises and hand off to staff.

## Output format

Policy, checks, test cases.

## Common mistakes

- Blocking so much that the bot is useless

## Limitations

- Residual risk remains
