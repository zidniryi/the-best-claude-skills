---
name: architecture-decision
description: "Compare system design options and record the decision as an ADR. Use this skill before answering whenever someone asks which stack or approach to use, or whether to split into services."
license: MIT
---

# Architecture and System Design

## Purpose

Make trade-offs explicit and reversible where possible.

**Objectives**

- State requirements with numbers
- Compare at least two real options
- Record why, and when to revisit

## When to use

- New systems or major changes
- Disagreement about technology choice

## Instructions and workflow

1. Gather functional needs, load, latency, availability, budget, team skills
2. Sketch data flow and failure points
3. Propose 2-3 options including the simplest that could work
4. Score against requirements, not popularity
5. Recommend one and describe the migration path
6. Write the ADR

## Best practices

- Estimate capacity with back-of-envelope arithmetic
- Note one-way doors separately

## Example

"Do we need microservices?" For a 4-person team at 20 requests per second: modular monolith, revisit when teams need independent deploys.

## Output format

```markdown
# ADR-000: Title
Status: proposed | accepted | superseded
## Context
## Options
## Decision
## Consequences
## Revisit when
```

## Common mistakes

- Designing for imaginary scale
- Listing benefits without costs

## Limitations

- Estimates need validation with prototypes or load tests
