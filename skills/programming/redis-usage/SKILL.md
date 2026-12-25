---
name: redis-usage
description: "Use Redis for caching, rate limiting, queues, and locks with expiry and failure handling. Use this skill before answering whenever someone mentions Redis."
license: MIT
---

# Redis Patterns

## Purpose

Fast auxiliary storage that fails safely.

**Objectives**

- Named and expiring keys
- Right data structure
- Known behaviour when down

## When to use

- Caching and rate limiting
- Memory growth

## Instructions and workflow

1. Define what happens if Redis is unavailable
2. Choose the structure for the access pattern
3. Namespace keys and set expiry
4. Make multi-step updates atomic
5. Set a memory limit and eviction policy, then monitor

## Best practices

- Keep Redis off the public network

## Example

```text
SET rate:user:42 1 EX 60 NX
INCR rate:user:42
```

## Output format

Key table with type, expiry, and purpose, plus code.

## Common mistakes

- Using `KEYS *` on a production server

## Limitations

- Durability depends on persistence settings
