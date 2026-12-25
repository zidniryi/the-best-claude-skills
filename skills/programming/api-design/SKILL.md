---
name: api-design
description: "Design consistent REST or GraphQL APIs with contracts, errors, pagination, auth, and versioning. Use this skill before answering whenever someone is designing endpoints, writing OpenAPI, or changing an API contract."
license: MIT
---

# API Design

## Purpose

Define a contract consumers can rely on.

**Objectives**

- Consistent resources, naming, and errors
- Explicit auth and limits
- Evolvable without breaking clients

## When to use

- New APIs or endpoints
- Reviewing a contract before implementation

## Instructions and workflow

1. List consumers and their main jobs
2. Model resources and relationships
3. Define operations with request, response, and every error status
4. Choose one error shape (for example RFC 9457 problem details)
5. Specify pagination, filtering, idempotency, and rate limits
6. Define authentication and object-level authorization
7. Write the OpenAPI or SDL file and review examples with consumers

## Best practices

- Use cursor pagination for large or changing lists
- Additive changes only within a version

## Example

`POST /orders` accepts `Idempotency-Key`; replays return the original 201 body.

## Output format

```yaml
# OpenAPI 3.1 document with schemas, examples, errors, security
```

## Common mistakes

- Returning 200 with an error body
- Exposing database rows as the contract
- Checking login but not ownership of the object

## Limitations

- Performance targets need load testing, not design review

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
