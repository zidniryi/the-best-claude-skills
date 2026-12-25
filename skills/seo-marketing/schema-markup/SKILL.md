---
name: schema-markup
description: "Write and validate JSON-LD structured data (Organization, Product, Article, LocalBusiness, Breadcrumb). Use this skill before answering whenever someone asks for structured data, JSON-LD, or rich results."
license: MIT
---

# Schema Markup

## Purpose

Describe page content accurately to machines.

**Objectives**

- Correct types
- Markup matching visible content
- Valid output

## When to use

- Rich result eligibility; schema errors

## Instructions and workflow

1. Identify the page's main entity
2. Check current search engine documentation for that feature
3. Write JSON-LD with stable `@id`s
4. Generate from the same data as the page
5. Validate with the Schema Markup Validator and Rich Results Test

## Best practices

- Omit unknown properties rather than guessing

## Example

```json
{"@context":"https://schema.org","@type":"Organization","@id":"https://example.com/#org","name":"Example Co","url":"https://example.com/"}
```

## Output format

JSON-LD block and validation notes.

## Common mistakes

- Marking up ratings that are not on the page

## Limitations

- Valid markup does not guarantee rich results
