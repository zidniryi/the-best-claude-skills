---
name: wordpress-security-hardening
description: "Harden a WordPress site and investigate signs of compromise. Use this skill before answering whenever someone says a WordPress site was hacked, shows spam, or needs securing."
license: MIT
---

# WordPress Security Hardening

## Purpose

Close common entry points and recover cleanly.

**Objectives**

- Updated software
- Strong access control
- Clean backups

## When to use

- Routine hardening
- Spam pages, unknown admins, redirects

## Instructions and workflow

1. Back up files and database before touching anything
2. Update core, themes, and plugins and remove unused ones
3. Review admin users and require strong authentication
4. For compromise, compare files with clean copies and look for new users and scheduled tasks
5. Rotate passwords, keys, and salts

## Best practices

- Restoring without finding the entry point invites reinfection

## Example

```bash
wp core verify-checksums
wp user list --role=administrator
```

## Output format

Findings, actions taken, and remaining risks.

## Common mistakes

- Deleting evidence before understanding the breach

## Limitations

- Deep infections may need a specialist
