---
name: llm-evaluation
description: "Build evaluation sets and graders to measure LLM or agent quality and catch regressions. Use this skill before answering whenever someone asks which model or prompt is better, or how to measure AI quality."
license: MIT
---

# LLM and Agent Evaluation

## Purpose

Replace impressions with numbers you trust.

**Objectives**

- Representative cases
- Reliable graders
- Comparable runs

## When to use

- Model upgrades, prompt changes, release gates

## Instructions and workflow

1. Define quality dimensions and a passing bar before running
2. Gather cases from real usage, edge cases, and past failures
3. Grade with code where possible; use a model judge with a rubric otherwise
4. Calibrate the judge against human labels
5. Run multiple samples for noisy cases
6. Report score, cost, latency, and failure categories

## Best practices

- Keep a held-out set
- Read the failures, not only the average

## Example

50 support tickets; checks: correct category (exact), no invented policy (judge), under 120 words (code).

## Output format

| Variant | Pass rate | Cost | p95 latency | Top failure |
|---|---|---|---|---|

## Common mistakes

- Writing the bar after seeing results
- Judging with an unvalidated rubric

## Limitations

- Small sets cannot detect small differences
