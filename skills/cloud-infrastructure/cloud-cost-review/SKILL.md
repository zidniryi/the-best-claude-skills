---
name: cloud-cost-review
description: "Review cloud architecture and billing for waste and risk on AWS, Google Cloud, or Azure. Use this skill before answering whenever someone says the cloud bill is too high or asks how to spend less."
license: MIT
---

# AWS, Google Cloud, and Azure Cost Review

## Purpose

Spend matched to need.

**Objectives**

- Find top cost drivers
- Safe savings
- Ongoing guardrails

## When to use

- Monthly reviews, bill spikes

## Instructions and workflow

1. Get billing export by service, tag, and month
2. Rank top drivers and recent changes
3. Check idle resources, oversizing, storage tiers, data transfer
4. Check public exposure found along the way
5. Estimate savings with assumptions
6. Set budgets and alerts

## Best practices

- Snapshot before removing anything; deletion needs owner approval

## Example

Unattached disks and an always-on staging cluster outweigh instance tuning.

## Output format

| Item | Monthly cost | Action | Saving | Risk |
|---|---|---|---|---|

## Common mistakes

- Buying commitments before rightsizing

## Limitations

- Prices must be checked with the provider
