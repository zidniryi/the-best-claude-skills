---
name: fine-tuning-dataset
description: "Decide whether fine-tuning is needed and prepare clean, split training data. Use this skill before answering whenever someone mentions fine-tuning, training a model on their data, or preparing examples for it."
license: MIT
---

# Fine-tuning Data Preparation

## Purpose

Quality data and a fair comparison.

**Objectives**

- Baseline first
- Deduplicated examples
- Held-out test

## When to use

- Consistent style or format needs
- Cost reduction with smaller models

## Instructions and workflow

1. Measure the best prompt baseline
2. Collect examples with rights to use them
3. Remove personal data and duplicates
4. Split train, validation, test
5. Compare tuned model to baseline

## Best practices

- A few hundred clean examples beat thousands of noisy ones

## Example

Ticket routing data balanced across categories.

## Output format

Data card and evaluation comparison.

## Common mistakes

- Test examples leaking into training

## Limitations

- Does not add up-to-date knowledge reliably
