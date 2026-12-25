---
name: dns-ssl-setup
description: "Configure DNS records, TLS certificates, and email authentication, and debug resolution. Use this skill before answering whenever someone is pointing a domain, editing DNS records, or sees a certificate warning."
license: MIT
---

# DNS and SSL Setup

## Purpose

Domains that resolve and encrypt correctly.

**Objectives**

- Correct records
- Auto-renewal
- Safe cutover

## When to use

- New domain
- Certificate warnings

## Instructions and workflow

1. Record current zone
2. Lower TTL before changes
3. Apply records after approval
4. Issue and auto-renew certificates
5. Verify with `dig` and a TLS check

## Best practices

- Keep a rollback copy of the zone

## Example

Apex and `www` both covered, one redirects.

## Output format

Record table and verification.

## Common mistakes

- Removing MX records during a web move

## Limitations

- Propagation takes time
