---
name: vpn-setup
description: "Set up site-to-site and remote-access VPNs with WireGuard or IPsec. Use this skill before answering whenever someone wants remote access or to link offices, or says a VPN tunnel passes no traffic."
license: MIT
---

# VPN and Remote Access

## Purpose

Private access with minimal exposure.

**Objectives**

- Strong authentication
- Least access
- Revocable users

## When to use

- Remote work and branch links
- Tunnel up but no traffic

## Instructions and workflow

1. Choose protocol by device support
2. Plan non-overlapping addresses
3. Create keys per user or device
4. Restrict routes and firewall rules
5. Test, document, and plan revocation

## Best practices

- One key per device

## Example

Tunnel up with no traffic: check allowed addresses, routes, and firewall on both ends.

## Output format

Configuration with placeholders for keys and test steps.

## Common mistakes

- Sharing private keys by chat

## Limitations

- Some networks block VPN traffic
