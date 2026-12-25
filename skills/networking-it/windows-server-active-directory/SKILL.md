---
name: windows-server-active-directory
description: "Manage users, groups, Group Policy, and domain health safely with PowerShell. Use this skill before answering whenever someone mentions Active Directory, Group Policy, or Windows Server users."
license: MIT
---

# Windows Server and Active Directory

## Purpose

Controlled identities and policies.

**Objectives**

- Role-based groups
- Tested policy
- Recoverable changes

## When to use

- Joiners and leavers
- Group Policy not applying

## Instructions and workflow

1. Confirm scope and backups
2. Preview changes with -WhatIf
3. Grant access through groups
4. Test policy on a pilot unit
5. Check replication and results

## Best practices

- Disable before deleting accounts

## Example

```powershell
Disable-ADAccount -Identity jdoe -WhatIf
```

## Output format

Commands, affected objects, rollback.

## Common mistakes

- Daily work with a domain admin account

## Limitations

- Forest-level changes need specialist review
