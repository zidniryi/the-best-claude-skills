---
name: sql-analysis
description: "Answer business questions with correct, readable SQL using CTEs and window functions. Use this skill before answering whenever someone asks a business question to be answered with a SQL query."
license: MIT
---

# SQL Data Analysis

## Purpose

Correct numbers from SQL.

**Objectives**

- Right grain
- Readable queries
- Checked totals

## When to use

- Ad hoc questions
- Cohorts and rankings

## Instructions and workflow

1. Confirm definitions and tables
2. Check grain and join keys
3. Build with CTEs
4. Use read-only access
5. Reconcile with a known total

## Best practices

- State time zone and date bounds

## Example

```sql
SELECT date_trunc('month', created_at) AS month, COUNT(DISTINCT user_id) FROM orders GROUP BY 1;
```

## Output format

Query, result, caveats.

## Common mistakes

- Joins that duplicate rows

## Limitations

- Depends on data quality
