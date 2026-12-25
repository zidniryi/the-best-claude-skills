---
name: secrets-management
description: "Find exposed secrets and move to vaults, rotation, and least privilege. Use this skill before answering whenever someone has passwords or API keys in code, chat, or a leaked repository."
license: MIT
---

# Secrets Management

## Purpose

Secrets are scoped, stored, and replaceable.

**Objectives**

- No secrets in git
- Rotation
- Audit

## When to use

- Leak found
- New project setup

## Instructions and workflow

1. Scan repository and history without printing values
2. Rotate anything exposed
3. Move to a secret store
4. Scope per environment
5. Add pre-commit and CI scanning

## Best practices

- Rotate first, clean history second

## Example

Shared admin key replaced by per-service tokens.

## Output format

Inventory by name and location, rotation status.

## Common mistakes

- Committing `.env`
- Removing a leaked key from code without rotating it

## Limitations

- Scanners miss unusual formats
