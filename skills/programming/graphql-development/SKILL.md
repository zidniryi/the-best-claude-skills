---
name: graphql-development
description: "Design GraphQL schemas and resolvers with batching, pagination, and authorization. Use this skill before answering whenever someone mentions GraphQL."
license: MIT
---

# GraphQL Development

## Purpose

Flexible queries without runaway cost.

**Objectives**

- Clear schema
- Batched loading
- Field-level security

## When to use

- New schemas
- Resolver N+1

## Instructions and workflow

1. Model the schema on client needs
2. Add connection-style pagination
3. Batch with a data loader
4. Authorize in the business layer
5. Limit depth and complexity

## Best practices

- Deprecate fields before removing

## Example

Loading 50 authors in one query through a loader instead of 50.

## Output format

SDL and resolver code.

## Common mistakes

- No query cost limit

## Limitations

- HTTP caching is harder than with REST
