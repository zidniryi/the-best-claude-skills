---
name: mikrotik-routeros
description: "Configure MikroTik routers for NAT, firewall, DHCP, queues, and VPN. Use this skill before answering whenever someone mentions MikroTik or RouterOS."
license: MIT
---

# MikroTik RouterOS

## Purpose

A secured and understandable router.

**Objectives**

- Protected management
- Ordered firewall rules
- Backups

## When to use

- Small office and ISP edge routers
- Bandwidth limits and port forwarding

## Instructions and workflow

1. Check RouterOS version and export the configuration
2. Use safe mode for remote changes
3. Restrict management services to trusted addresses
4. Build input and forward rules in order
5. Test and export again

## Best practices

- Keep RouterOS updated after reading the changelog

## Example

```routeros
/export file=before-change
/ip service disable telnet,ftp
```

## Output format

Commands, rule order explanation, rollback.

## Common mistakes

- Leaving management open to the internet

## Limitations

- Version 6 and 7 syntax differ
