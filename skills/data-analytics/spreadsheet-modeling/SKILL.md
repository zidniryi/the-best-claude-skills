---
name: spreadsheet-modeling
description: "Build clear spreadsheets with inputs, calculations, checks, and formulas that survive edits. Use this skill before answering whenever someone needs a spreadsheet, calculator, or help with Excel or Sheets formulas."
license: MIT
---

# Spreadsheet Modeling

## Purpose

Sheets others can trust.

**Objectives**

- Separated inputs
- Consistent formulas
- Checks

## When to use

- Calculators and trackers
- Fixing broken formulas

## Instructions and workflow

1. Define outputs
2. Put inputs on their own sheet
3. Use one formula per column
4. Add validation and totals checks
5. Document assumptions

## Best practices

- Avoid merged cells in data tables

## Example

`=XLOOKUP(A2, Products[ID], Products[Price], "missing")`

## Output format

Sheet structure and formulas.

## Common mistakes

- Typed numbers inside formulas

## Limitations

- Large data belongs in a database
