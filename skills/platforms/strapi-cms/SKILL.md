---
name: strapi-cms
description: "Model content, permissions, and APIs in Strapi for frontend consumption. Use this skill before answering whenever someone mentions Strapi."
license: MIT
---

# Headless CMS with Strapi

## Purpose

Editable content with safe access.

**Objectives**

- Reusable components
- Least public access
- Predictable responses

## When to use

- New content types
- Empty or forbidden API responses

## Instructions and workflow

1. Check the Strapi version
2. Model content and components
3. Set role permissions
4. Populate only needed relations
5. Plan migrations and backups

## Best practices

- Keep write routes private

## Example

A 403 often means the public role lacks `find`.

## Output format

Content model and query examples.

## Common mistakes

- Populating everything

## Limitations

- Response shapes differ by major version
