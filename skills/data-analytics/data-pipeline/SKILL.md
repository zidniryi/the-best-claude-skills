---
name: data-pipeline
description: "Build reliable ETL or ELT with idempotent loads, tests, and alerts. Use this skill before answering whenever someone wants to move data between systems on a schedule, or mentions ETL."
license: MIT
---

# Data Pipeline Engineering

## Purpose

Data arrives complete and on time.

**Objectives**

- Idempotency
- Quality checks
- Backfills

## When to use

- New pipelines
- Silent data errors

## Instructions and workflow

1. Define sources, freshness, owners
2. Load raw data unchanged
3. Transform in versioned code
4. Add uniqueness, null, and volume checks
5. Make reruns safe

## Best practices

- Partition by date for backfills

## Example

Upsert on order ID so reruns do not duplicate.

## Output format

DAG, models, checks.

## Common mistakes

- Append-only reruns

## Limitations

- Source changes break pipelines
