---
name: django-development
description: "Build Django apps with models, forms or serializers, permissions, and efficient ORM queries. Use this skill before answering whenever someone mentions Django."
license: MIT
---

# Django Development

## Purpose

Secure Django features using built-ins.

**Objectives**

- Migrations
- Object permissions
- Few queries

## When to use

- New views and APIs
- N+1 queries

## Instructions and workflow

1. Check Django version and conventions
2. Model data and migrate
3. Validate with forms or serializers
4. Enforce permissions per object
5. Use `select_related` and `prefetch_related`
6. Write tests

## Best practices

- Keep `DEBUG` off in production

## Example

Filter querysets by `request.user` so IDs cannot be guessed.

## Output format

Models, views, URLs, tests.

## Common mistakes

- Disabling CSRF to fix a form

## Limitations

- Async support varies by feature
