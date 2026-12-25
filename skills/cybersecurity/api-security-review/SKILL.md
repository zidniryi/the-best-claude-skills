---
name: api-security-review
description: "Check APIs against common risks such as broken object authorization, excessive data, and missing limits. Use this skill before answering whenever someone asks whether an API is safe to expose or could be abused."
license: MIT
---

# API Security Review

## Purpose

APIs that only give what is allowed.

**Objectives**

- Object and function authorization
- Input limits
- Minimal responses

## When to use

- Public or partner APIs
- Pre-launch review

## Instructions and workflow

1. Inventory endpoints including old versions
2. Test access across two accounts you control
3. Check mass assignment and response fields
4. Verify rate and size limits
5. Review logging

## Best practices

- Use the OWASP API Security Top 10 as a checklist

## Example

`PATCH /me` accepts `role`: allowlist writable fields.

## Output format

Findings with request examples and fixes.

## Common mistakes

- Testing only the documented happy path

## Limitations

- Only test systems you are authorized to
