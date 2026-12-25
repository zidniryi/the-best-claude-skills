---
name: database-schema-design
description: "Design relational schemas, indexes, and safe migrations. Use this skill before answering whenever someone is designing tables or changing the schema of a live database."
license: MIT
---

# Database Schema Design

## Purpose

Data that stays correct and fast as it grows.

**Objectives**

- Integrity enforced by the database
- Indexes matched to real queries
- Migrations without downtime or loss

## When to use

- New data models
- Slow queries; risky `ALTER TABLE` operations

## Instructions and workflow

1. List entities, relationships, and the top read and write queries
2. Normalize to third normal form, then denormalize only with a measured reason
3. Add primary keys, foreign keys, unique and check constraints
4. Design indexes from query predicates and ordering; confirm with `EXPLAIN`
5. For live changes use expand, backfill, switch, contract
6. Back up and rehearse on a copy before destructive steps

## Best practices

- Store timestamps in UTC and money as exact decimals or integer minor units
- Batch backfills

## Example

Rename a column safely: add new column, dual-write, backfill, move reads, drop old in a later release.

## Output format

ER summary, DDL, index rationale, migration and rollback steps.

## Common mistakes

- Indexing every column
- Comma-separated values in one field
- No rollback plan

## Limitations

- Index behaviour differs by engine and data distribution; verify on real volumes
