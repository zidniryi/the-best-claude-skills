---
name: no-code-automation
description: "Design reliable automations in n8n, Zapier, Make, or similar with error handling and idempotency. Use this skill before answering whenever someone wants to connect apps automatically with Zapier, Make, or similar."
license: MIT
---

# No-Code and Workflow Automation

## Purpose

Automations that fail visibly, not silently.

**Objectives**

- Clear trigger
- Deduplication
- Alerts

## When to use

- Connecting apps, replacing manual copying

## Instructions and workflow

1. Map the manual process and volume
2. Define trigger, unique key, and steps
3. Add validation, retries, and error branch
4. Store credentials in the platform vault
5. Test with sample data, then enable after approval
6. Document owner and off switch

## Best practices

- Start with a draft-only mode for outbound messages

## Example

Form lead: dedupe by email, create CRM contact, notify owner, log failures.

## Output format

Flow diagram, field mapping, failure handling.

## Common mistakes

- Loops between two syncing apps

## Limitations

- Rate and plan limits apply
