---
name: forecasting
description: "Forecast demand or revenue with baselines, backtests, and ranges. Use this skill before answering whenever someone asks to predict future sales, demand, or traffic."
license: MIT
---

# Forecasting

## Purpose

Useful ranges, not false precision.

**Objectives**

- Baseline
- Backtest
- Uncertainty

## When to use

- Sales and capacity planning
- Seasonal demand

## Instructions and workflow

1. Inspect trend, seasonality, outliers
2. Build a naive baseline
3. Compare methods on past holdouts
4. Report ranges
5. Track actuals

## Best practices

- Note known events such as launches, holidays, and price changes

## Example

Seasonal naive beats a complex model on two years of data.

## Output format

Forecast table with intervals and error.

## Common mistakes

- Extrapolating a short spike

## Limitations

- Cannot predict shocks
