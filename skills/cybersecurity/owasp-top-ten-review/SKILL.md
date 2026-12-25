---
name: owasp-top-ten-review
description: "Check a web application category by category against the OWASP Top 10 and record evidence. Use this skill before answering whenever someone asks for an OWASP check of a web application they may test."
license: MIT
---

# OWASP Top 10 Review

## Purpose

Cover the common web risks without skipping any.

**Objectives**

- Check each category explicitly
- Record evidence or "not tested"
- Prioritize fixes

## When to use

- Pre-launch review of a web app you own or may test
- A client or auditor asks for OWASP coverage

## Instructions and workflow

1. Confirm authorization, scope, and the current Top 10 edition on owasp.org
2. Map each category to the app's features and code
3. Review code and configuration first, then test in staging
4. Mark each category pass, fail, or not tested with evidence
5. Rank failures by exploitability and impact

## Best practices

- "Not tested" is a valid and honest result

## Example

Access control: user A requests user B's order ID in staging and receives it. Fail, high.

## Output format

| Category | Result | Evidence | Fix |
|---|---|---|---|

## Common mistakes

- Reporting a category as passed because a scanner was quiet

## Limitations

- The Top 10 is an awareness list, not a complete security standard
