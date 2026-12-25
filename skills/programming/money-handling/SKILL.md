---
name: money-handling
description: "Calculate prices, taxes, discounts, and currency conversion without rounding errors. Use this skill before answering whenever someone calculates prices, tax, discounts, or currency, or totals are off by cents."
license: MIT
---

# Money and Currency Handling

## Purpose

Totals that reconcile to the cent.

**Objectives**

- Exact representation
- Defined rounding points
- Currency always attached

## When to use

- Pricing and billing code
- Totals off by a cent

## Instructions and workflow

1. Use integer minor units or a decimal type
2. Keep the currency code with every amount
3. Write down where and how rounding happens
4. Allocate remainders so parts sum to the total
5. Record the exchange rate and its date
6. Test awkward values

## Best practices

- Not every currency has two decimals

## Example

Splitting 100 into three gives 33.34, 33.33, 33.33.

## Output format

Rounding rules, code, and test table.

## Common mistakes

- Floating point for money

## Limitations

- Tax rounding rules depend on jurisdiction
