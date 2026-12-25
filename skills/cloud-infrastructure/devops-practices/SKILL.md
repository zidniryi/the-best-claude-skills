---
name: devops-practices
description: "Assess how software moves from commit to production and plan improvements using delivery metrics. Use this skill before answering whenever someone says releases are slow, manual, or scary."
license: MIT
---

# DevOps Engineering Practices

## Purpose

Ship smaller changes, more safely.

**Objectives**

- Visible delivery flow
- Less manual work
- Fast recovery

## When to use

- Slow or stressful releases
- Planning a platform or DevOps roadmap

## Instructions and workflow

1. Map the path from commit to production, including waits
2. Measure deployment frequency, lead time, change failure rate, and recovery time
3. Find the largest wait or manual step
4. Automate or remove it
5. Re-measure and repeat

## Best practices

- Improve one constraint at a time

## Example

A weekly manual release becomes daily after the database step is scripted and reviewed.

## Output format

Flow map, current metrics, and the next three improvements.

## Common mistakes

- Buying tools before understanding the flow

## Limitations

- Team habits change more slowly than pipelines
