---
name: email-deliverability
description: "Diagnose email landing in spam by checking authentication, reputation, list quality, and content. Use this skill before answering whenever someone says emails land in spam or bounce."
license: MIT
---

# Email Deliverability

## Purpose

Wanted mail reaches the inbox.

**Objectives**

- Authenticated domain
- Clean list
- Healthy reputation

## When to use

- Spam placement and bounces
- Setting up a sending domain

## Instructions and workflow

1. Check SPF, DKIM, and DMARC records and alignment
2. Read bounce messages and complaint rates
3. Review list source and inactive addresses
4. Check one-click unsubscribe and sender requirements
5. Warm up volume gradually

## Best practices

- Start DMARC in monitoring mode, then tighten

## Example

Two SPF records on one domain: merge into one.

## Output format

Record checks, findings, and ordered fixes.

## Common mistakes

- Buying or scraping addresses, then blaming the mail provider for spam placement

## Limitations

- Inbox providers do not disclose their filtering
