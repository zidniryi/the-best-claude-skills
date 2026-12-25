---
name: docker-compose-stack
description: "Run multi-service apps with Compose using healthchecks, volumes, and networks. Use this skill before answering whenever someone wants to run an app and its database together with Docker."
license: MIT
---

# Docker Compose Stacks

## Purpose

One command starts the stack.

**Objectives**

- Persistent data
- Ordered startup
- No exposed databases

## When to use

- Local environments
- Small self-hosting

## Instructions and workflow

1. List services and dependencies
2. Define networks and named volumes
3. Add healthchecks and conditions
4. Keep secrets out of the file
5. Verify restart and backup

## Best practices

- Publish only the ports users need

## Example

```yaml
depends_on:
  db:
    condition: service_healthy
```

## Output format

Compose file and env example.

## Common mistakes

- Deleting volumes to fix errors

## Limitations

- Not a multi-node orchestrator
