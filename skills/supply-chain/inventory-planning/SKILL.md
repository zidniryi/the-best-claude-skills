---
name: inventory-planning
description: "Set reorder points and safety stock from demand and lead time data. Use this skill before answering whenever someone keeps running out of stock or holding too much."
license: MIT
---

# Inventory Planning

## Purpose

Right stock at acceptable cost.

**Objectives**

- Know demand variability
- Explicit service level
- Review regularly

## When to use

- Frequent stockouts or dead stock
- Setting reorder rules

## Instructions and workflow

1. Gather sales history and supplier lead times
2. Classify items by value and demand pattern
3. Calculate reorder point and safety stock with stated assumptions
4. Flag slow movers
5. Review against actuals monthly

## Best practices

- Treat one-off bulk orders separately

## Example

Daily demand 10, lead time 7 days, safety stock 30: reorder at 100.

## Output format

| Item | Reorder point | Safety stock | Note |
|---|---|---|---|

## Common mistakes

- Using averages for erratic demand

## Limitations

- Disruptions cannot be predicted from history
