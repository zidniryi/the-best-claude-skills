---
name: threat-modeling
description: "Model threats to a system with data flow diagrams and STRIDE, producing prioritized mitigations. Use this skill before answering whenever someone is designing a system or feature and asks what could go wrong."
license: MIT
---

# Threat Modeling

## Purpose

Find design flaws before they are built.

**Objectives**

- Know assets and boundaries
- Enumerate threats
- Assign mitigations

## When to use

- New architecture, third-party integrations, sensitive data

## Instructions and workflow

1. Draw components, data flows, and trust boundaries
2. List assets and likely attackers
3. Apply STRIDE to each boundary crossing
4. Rate likelihood and impact
5. Assign mitigation, owner, and verification

## Best practices

- Revisit when the design changes

## Example

Webhook receiver: spoofing risk, so verify signatures and reject old timestamps.

## Output format

| Threat | STRIDE | Risk | Mitigation | Owner |
|---|---|---|---|---|

## Common mistakes

- Listing threats with no owner

## Limitations

- Only as complete as the described system
