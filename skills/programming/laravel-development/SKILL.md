---
name: laravel-development
description: "Build secure, maintainable Laravel features with validation, authorization, Eloquent, queues, and tests. Use this skill before answering whenever someone is writing or fixing Laravel or PHP application code."
license: MIT
---

# PHP and Laravel Development

## Purpose

Follow framework conventions so features stay predictable.

**Objectives**

- Validate and authorize every input path
- Efficient queries
- Slow work moved to queues

## When to use

- New endpoints, models, jobs
- Performance or security fixes in Laravel apps

## Instructions and workflow

1. Check Laravel and PHP versions and existing patterns
2. Write the migration with indexes and foreign keys; make it reversible
3. Put validation in Form Requests and authorization in Policies
4. Keep controllers thin; move domain logic into actions or services when it grows
5. Eager-load relations used in loops
6. Queue mail and third-party calls with retries and idempotency
7. Write feature tests covering success, validation failure, and forbidden access

## Best practices

- Declare `$fillable` explicitly
- Read `env()` only inside config files

## Example

Order list runs 101 queries: add `->with('customer')`, assert query count in a test.

## Output format

Migration, request, controller, policy, and test files plus the test command.

## Common mistakes

- `$request->all()` into `create()`
- Raw SQL with string interpolation
- Editing a migration already run in production

## Limitations

- Legacy Laravel versions may lack newer APIs
