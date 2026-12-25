---
name: n8n-workflows
description: "Build n8n workflows with triggers, error handling, credentials, and self-hosting care. Use this skill before answering whenever someone mentions n8n."
license: MIT
---

# n8n Workflows

## Purpose

Automations that can be trusted unattended.

**Objectives**

- Idempotent flows
- Error workflow
- Secured instance

## When to use

- Integrating apps
- Failed or duplicated runs

## Instructions and workflow

1. Define trigger and unique key
2. Store secrets in credentials
3. Add retries and an error workflow
4. Test with pinned sample data
5. Activate after approval and monitor executions

## Best practices

- Back up workflows and the encryption key

## Example

New form entry: dedupe, create record, notify, log failure.

## Output format

Node list, mapping, failure handling.

## Common mistakes

- Exposing the editor to the internet without protection

## Limitations

- Node behaviour changes between versions
