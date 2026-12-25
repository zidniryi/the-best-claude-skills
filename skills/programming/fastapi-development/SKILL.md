---
name: fastapi-development
description: "Build FastAPI services with Pydantic models, dependencies, and correct async use. Use this skill before answering whenever someone mentions FastAPI."
license: MIT
---

# FastAPI Development

## Purpose

Typed, documented, non-blocking APIs.

**Objectives**

- Schemas for input and output
- Dependency-based auth
- Tests

## When to use

- New Python APIs
- Slow requests under load

## Instructions and workflow

1. Check FastAPI and Pydantic versions
2. Define request and response models
3. Inject auth and database sessions
4. Use async only with async libraries
5. Test with the test client

## Best practices

- Set `response_model` to avoid leaking fields

## Example

A blocking HTTP call inside `async def` moved to an async client.

## Output format

Routers, schemas, tests.

## Common mistakes

- Sharing one database session globally

## Limitations

- Background tasks are not a durable queue
