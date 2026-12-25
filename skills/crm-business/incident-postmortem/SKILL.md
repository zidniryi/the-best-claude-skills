---
name: incident-postmortem
description: "Write blameless postmortems with timeline, contributing factors, and owned actions. Use this skill before answering whenever someone wants a write-up of an outage or a serious mistake."
license: MIT
---

# Incident Postmortems

## Purpose

Turn an incident into lasting fixes.

**Objectives**

- Factual timeline
- System causes
- Tracked actions

## When to use

- Production outages
- Repeated operational errors

## Instructions and workflow

1. Collect logs, messages, and decisions with times
2. Describe customer and business impact
3. Ask what made the failure possible and hard to detect
4. Agree a few actions with owners and dates
5. Share the report and follow up

## Best practices

- Describe decisions with the information available then

## Example

Cause: deploy had no health gate, not "engineer pushed bad code".

## Output format

Summary, impact, timeline, factors, actions.

## Common mistakes

- Ending with "be more careful"

## Limitations

- Memory is unreliable, so prefer recorded evidence
