---
name: internationalization
description: "Prepare apps and sites for multiple languages and regions with message catalogs and locale formatting. Use this skill before answering whenever someone wants another language or has broken translations."
license: MIT
---

# Internationalization and Localization

## Purpose

Each locale reads naturally and works.

**Objectives**

- No hardcoded strings
- Correct plurals and formats
- Layouts that flex

## When to use

- Adding a language
- Text overflow or mixed languages

## Instructions and workflow

1. Extract strings with descriptive keys and context
2. Use plural and placeholder rules from the i18n library
3. Format numbers, dates, and currency by locale
4. Define URL and fallback strategy, with hreflang for sites
5. Test with long text and right-to-left if needed

## Best practices

- Never build sentences by joining fragments

## Example

`You have {count, plural, one {# file} other {# files}}`

## Output format

Catalog structure, code changes, translator notes.

## Common mistakes

- Using flags to represent languages

## Limitations

- Machine translation needs native review
