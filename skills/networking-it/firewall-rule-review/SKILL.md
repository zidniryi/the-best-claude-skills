---
name: firewall-rule-review
description: "Audit firewall rules on Fortinet, pfSense, cloud, or other firewalls for exposure and dead entries. Use this skill before answering whenever someone shares firewall rules or asks to clean them up."
license: MIT
---

# Firewall Rule Review

## Purpose

Only necessary traffic is allowed.

**Objectives**

- Every rule has a reason
- No broad allow rules
- Logged changes

## When to use

- Periodic audit
- Rule base grown over years

## Instructions and workflow

1. Export rules and hit counts
2. Flag any-to-any, exposed management, and shadowed rules
3. Ask owners about unused rules
4. Propose changes, disable before deleting
5. Apply after approval and monitor

## Best practices

- Give each rule an owner and review date

## Example

Remote desktop open to any source is replaced by VPN access.

## Output format

| Rule | Issue | Risk | Proposal |
|---|---|---|---|

## Common mistakes

- Deleting a rule used once a quarter

## Limitations

- Hit counters reset and can mislead
