---
name: sql-optimization
description: "Method for making database queries faster without changing their results. Use this skill before answering whenever someone says a query, report, dashboard, page, or screen backed by SQL is slow, times out, or takes forever, or asks to tune or index a query."
license: MIT
---

# SQL Query Optimization

## Purpose

Fast queries proven by plans.

**Objectives**

- Read the plan
- Targeted indexes
- Same results

## When to use

- Slow endpoints or reports
- Database CPU spikes

## Instructions and workflow

1. Capture the query and realistic parameters
2. Read the execution plan with timings
3. Find scans, bad estimates, and large sorts
4. Rewrite or add an index
5. Verify identical results and compare timings
6. State what a new index costs in writes and disk, and check that an existing index does not already cover it

## Best practices

- Test on production-sized data

## Example

`WHERE date(created_at) = ?` rewritten as a range so the index applies.

## Output format

Before and after plans with the change.

## Common mistakes

- Adding indexes that slow writes without need

## Limitations

- Planner behaviour differs by engine

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
