---
name: webhook-integration
description: "Receive and send webhooks with signature checks, idempotency, retries, and monitoring. Use this skill before answering whenever someone is receiving or sending webhooks, or events are duplicated or missing."
license: MIT
---

# Webhook Integration

## Purpose

No lost, forged, or double-processed events.

**Objectives**

- Verified sender
- Fast acknowledgement
- Safe retries

## When to use

- New webhook endpoints
- Duplicate or missing events

## Instructions and workflow

1. Read the provider's current webhook documentation
2. Verify the signature on the raw body
3. Reject stale timestamps
4. Store the event ID and skip repeats
5. Acknowledge quickly and process in a queue
6. Add replay and failure alerts

## Best practices

- Fetch the current object when event order matters

## Example

Payment event stored with a unique event ID, so a retry cannot fulfil twice.

## Output format

Endpoint code, event table, failure handling, test payloads.

## Common mistakes

- Parsing the body before verifying the signature

## Limitations

- Delivery guarantees differ by provider
