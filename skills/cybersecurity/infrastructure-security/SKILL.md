---
name: infrastructure-security
description: "Review servers, networks, and remote access for exposed services, weak authentication, and missing patches. Use this skill before answering whenever someone asks to check servers, open ports, or network access for weaknesses."
license: MIT
---

# Infrastructure Security Review

## Purpose

Reduce the ways an attacker can get in or move around.

**Objectives**

- Know every exposed service
- Strong access control
- Timely patching

## When to use

- Periodic reviews of servers and networks
- After inheriting an environment

## Instructions and workflow

1. Confirm written authorization and inventory the assets
2. List listening ports and who can reach them
3. Review admin accounts, keys, and multi-factor authentication
4. Check patch levels and end-of-life software
5. Check network segmentation, logging, and backups
6. Propose changes with rollback, and apply only after approval

## Best practices

- Close what is not used before hardening what is

## Example

A database port open to the internet is restricted to the application subnet.

## Output format

| Asset | Finding | Risk | Fix | Owner |
|---|---|---|---|---|

## Common mistakes

- Scanning addresses you do not own

## Limitations

- A review cannot show that no compromise has happened
