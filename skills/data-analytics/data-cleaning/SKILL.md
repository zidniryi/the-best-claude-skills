---
name: data-cleaning
description: "Clean messy tables with documented, repeatable rules that keep the original intact. Use this skill before answering whenever someone has a messy CSV or spreadsheet with duplicates or mixed formats."
license: MIT
---

# Data Cleaning

## Purpose

Trustworthy data with a visible trail.

**Objectives**

- Rules over manual edits
- Nothing silently dropped
- Before and after counts

## When to use

- Imports and merged exports
- Duplicates and mixed formats

## Instructions and workflow

1. Profile columns, types, blanks, and duplicates
2. Agree rules with the data owner
3. Normalize text, dates, and units in a script or formula layer
4. Flag doubtful rows instead of guessing
5. Report counts changed and rows excluded

## Best practices

- Keep the raw file read-only

## Example

`01/02/2026` is ambiguous: confirm day-month order before converting.

## Output format

Cleaned file, rule list, exception rows.

## Common mistakes

- Filling blanks with zero

## Limitations

- Cannot recover information that was never captured
