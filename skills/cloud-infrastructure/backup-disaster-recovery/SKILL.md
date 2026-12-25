---
name: backup-disaster-recovery
description: "Design backups with RPO and RTO targets and tested restores. Use this skill before answering whenever someone asks about backups, restoring data, or recovering from a lost server."
license: MIT
---

# Backup and Disaster Recovery

## Purpose

Recover, not just back up.

**Objectives**

- Agreed targets
- Isolated copies
- Proven restores

## When to use

- New systems; audit findings

## Instructions and workflow

1. List data and agree acceptable loss and downtime
2. Apply 3-2-1 with one immutable or offline copy
3. Automate and encrypt; store keys separately
4. Alert on failures and stale backups
5. Restore to a clean environment on a schedule and time it

## Best practices

- A backup that was never restored is unverified

## Example

RPO 15 minutes needs point-in-time recovery, not nightly dumps.

## Output format

Backup matrix and restore runbook.

## Common mistakes

- Copies on the same server

## Limitations

- Replication alone does not protect against deletion
