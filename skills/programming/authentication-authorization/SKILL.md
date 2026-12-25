---
name: authentication-authorization
description: "Implement login, sessions, OAuth or OIDC, and role or object permissions using proven libraries. Use this skill before answering whenever someone is adding login, roles, or permissions, or has an access bug."
license: MIT
---

# Authentication and Authorization

## Purpose

Only the right people do the right things.

**Objectives**

- Proven libraries
- Secure sessions
- Deny by default

## When to use

- Adding login or roles
- Access control bugs

## Instructions and workflow

1. Define actors, resources, and actions
2. Choose an established provider or library
3. Set secure, HttpOnly, SameSite cookies and expiry
4. Check authorization on every server action
5. Cover reset, logout, and revocation
6. Test forbidden paths

## Best practices

- Never write your own password hashing

## Example

A policy function `canEdit(user, doc)` used by every route.

## Output format

Flow diagram, code, permission matrix.

## Common mistakes

- Hiding a button instead of enforcing on the server

## Limitations

- High-risk systems need security review
