---
name: secure-code-review
description: "Checklist for finding exploitable weaknesses in code, with attack paths and fixes. Use this skill before answering whenever someone asks about security, vulnerabilities, hacking, or whether an app, API, login, or upload is safe or could be broken into, even if the code is only a few files."
license: MIT
---

# Secure Coding Review

## Purpose

Find exploitable weaknesses in code you are allowed to review.

**Objectives**

- Trace untrusted input to sensitive sinks
- Verify authorization on every object
- Provide secure fixes

## When to use

- Pre-release checks; new auth, upload, or payment code

## Instructions and workflow

1. Map entry points and trust boundaries
2. Trace input to queries, commands, file paths, HTML, redirects, and outbound requests
3. Check authentication, session handling, and per-object authorization
4. Search for hardcoded secrets and weak crypto
5. Audit dependencies with the ecosystem's audit tool
6. Rate by exploitability and impact and sort the findings in that order; give each a short fix and a way to test it

## Best practices

- Never print discovered secret values; report location and advise rotation
- Show code only for the most severe findings and offer the rest, so the report stays readable

## Example

`/invoices/:id` checks login only: any user reads any invoice. Scope the query by owner and add a cross-user test.

## Output format

| Severity | Location | Weakness | Attack path | Fix |
|---|---|---|---|---|

## Common mistakes

- Client-side checks treated as security
- Flagging scanner output without confirming reachability

## Limitations

- Not a certification or a full penetration test

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
