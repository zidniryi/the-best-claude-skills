---
name: cloud-security-review
description: "Review cloud identity, network exposure, storage, and logging with read-only checks. Use this skill before answering whenever someone asks whether their AWS, Azure, or Google Cloud account is secure."
license: MIT
---

# Cloud Security Review

## Purpose

Close the common cloud gaps.

**Objectives**

- Least privilege
- No accidental public data
- Audit trails

## When to use

- Periodic reviews
- New accounts

## Instructions and workflow

1. Confirm authorization and use read-only access
2. Review admins, MFA, and long-lived keys
3. Find public storage and open ports
4. Check encryption and backups
5. Verify audit logging

## Best practices

- Fix identity before network

## Example

A wildcard policy replaced with specific actions.

## Output format

| Severity | Resource | Risk | Fix |
|---|---|---|---|

## Common mistakes

- Applying fixes without owner approval

## Limitations

- Point-in-time view
