---
name: github-actions
description: "Write and debug GitHub Actions workflows with matrices, caching, and least permissions. Use this skill before answering whenever someone mentions a GitHub Actions workflow that is failing, slow, or needs writing."
license: MIT
---

# GitHub Actions

## Purpose

Fast, safe workflows.

**Objectives**

- Minimal permissions
- Cached installs
- Clear failures

## When to use

- Workflow errors
- Long CI times

## Instructions and workflow

1. Read the failing step log
2. Reproduce the command locally
3. Check triggers and permissions
4. Cache and parallelize
5. Cancel superseded runs

## Best practices

- Use concurrency groups

## Example

```yaml
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
```

## Output format

Workflow diff and reason.

## Common mistakes

- `pull_request_target` running fork code

## Limitations

- Runner images change
