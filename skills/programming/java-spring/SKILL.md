---
name: java-spring
description: "Build Spring Boot services with layered design, validation, transactions, and tests. Use this skill before answering whenever someone mentions Java or Spring Boot."
license: MIT
---

# Java and Spring Boot

## Purpose

Maintainable enterprise services.

**Objectives**

- Constructor injection
- Correct transactions
- Tested slices

## When to use

- New endpoints
- Lazy loading and N+1 issues

## Instructions and workflow

1. Check Java and Spring versions
2. Separate controller, service, repository
3. Validate request DTOs
4. Put transaction boundaries on services
5. Test with slice and integration tests

## Best practices

- Do not expose entities as API responses

## Example

`@Transactional` on a private method has no effect; move it to the public service method.

## Output format

Classes, configuration, and test results.

## Common mistakes

- Field injection and swallowed exceptions

## Limitations

- APIs differ between major versions
