---
name: ab-test-analysis
description: "Check experiment validity and report effect size with uncertainty. Use this skill before answering whenever someone has A/B test results and asks which version won."
license: MIT
---

# A/B Test Analysis

## Purpose

Trustworthy decisions.

**Objectives**

- Valid assignment
- Effect and interval
- Guardrails

## When to use

- Test readouts
- Surprising results

## Instructions and workflow

1. Check sample ratio
2. Confirm planned duration and metric
3. Compute difference and confidence interval
4. Review guardrails
5. Recommend ship, stop, or retest

## Best practices

- Treat segments as hypotheses

## Example

Uplift 1 percent with interval from -1 to 3 is inconclusive.

## Output format

Result table and recommendation.

## Common mistakes

- Peeking and stopping early

## Limitations

- Small samples cannot find small effects
