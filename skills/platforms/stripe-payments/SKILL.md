---
name: stripe-payments
description: "Integrate Stripe checkout, subscriptions, and webhooks with idempotency and test mode. Use this skill before answering whenever someone mentions Stripe, checkout, subscriptions, or paid orders not arriving."
license: MIT
---

# Stripe Payment Integration

## Purpose

Payments recorded once and correctly.

**Objectives**

- Hosted or official components
- Webhook as source of truth
- Test coverage

## When to use

- New checkout or subscriptions
- Paid orders not fulfilled

## Instructions and workflow

1. Read current Stripe docs
2. Choose hosted checkout where possible
3. Compute amounts on the server
4. Verify webhook signatures and dedupe events
5. Test cards, failures, refunds in test mode

## Best practices

- Never store card numbers

## Example

Fulfil on the completed payment event, not on the success page redirect.

## Output format

Server code, event list, test plan.

## Common mistakes

- Trusting an amount sent by the browser

## Limitations

- Never uses live keys or moves money
