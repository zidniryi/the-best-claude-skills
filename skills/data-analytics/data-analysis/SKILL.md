---
name: data-analysis
description: "Method for getting correct numbers from data files. Use this skill before answering whenever someone asks for totals, revenue, sales, counts, averages, or trends from a CSV, spreadsheet, export, or folder of data, even if it is a small file or a simple sum."
license: MIT
---

# Data Analysis

## Purpose

Answers that hold up.

**Objectives**

- Validate data first
- Reproducible steps
- State uncertainty

## When to use

- Business questions, exploratory analysis

## Instructions and workflow

1. Restate the question and the decision it informs
2. Profile types, nulls, duplicates, ranges, grain
3. Clean without altering the source file
4. Compute, then reconcile row counts and totals separately for each currency or unit; never add unlike units, even as a check
5. Visualize the key comparison
6. Report finding, confidence, and caveats, and show how the number changes under the main alternative assumption (duplicates, refunds, missing values)

## Best practices

- Show denominators with percentages

## Example

Revenue jump traced to duplicated rows after a join; fixed grain first.

## Output format

Answer, evidence table or chart, method, caveats.

## Common mistakes

- Causation claimed from correlation

## Limitations

- Cannot fix biased collection

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
