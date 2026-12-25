---
name: linux-vps-hardening
description: "Set up and harden a Linux VPS with SSH keys, firewall, updates, and backups without locking yourself out. Use this skill before answering whenever someone is setting up or securing a Linux server or VPS."
license: MIT
---

# Linux and VPS Administration

## Purpose

A maintainable and defended server.

**Objectives**

- Key-only access
- Minimal exposed ports
- Automatic security updates

## When to use

- New VPS; inherited servers

## Instructions and workflow

1. Identify distribution and existing services
2. Create a sudo user and install the SSH key
3. Verify login in a second session before disabling root and passwords
4. Allow SSH in the firewall before enabling it
5. Enable unattended security updates and brute-force protection
6. Configure backups and monitoring

## Best practices

- Keep the original session open until verified

## Example

```bash
sudo ufw allow OpenSSH && sudo ufw enable
```

## Output format

Commands run, ports open, rollback notes.

## Common mistakes

- Enabling the firewall before allowing SSH

## Limitations

- Baseline only; compliance regimes need more
