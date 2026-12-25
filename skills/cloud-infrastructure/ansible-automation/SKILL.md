---
name: ansible-automation
description: "Write idempotent Ansible playbooks and roles with check mode and vaulted secrets. Use this skill before answering whenever someone wants to configure several servers the same way or mentions Ansible playbooks."
license: MIT
---

# Ansible Automation

## Purpose

Servers configured the same way every time.

**Objectives**

- Idempotent tasks
- Inventory per environment
- Safe rollout

## When to use

- Server fleets
- Manual setup drift

## Instructions and workflow

1. Define inventory
2. Use modules rather than shell
3. Encrypt secrets with Vault
4. Run check and diff
5. Apply to one host, then batches

## Best practices

- A second run should change nothing

## Example

Handler restarts the service only when config changes.

## Output format

Playbook and run summary.

## Common mistakes

- Running against all hosts first

## Limitations

- Check mode is not exact for every module
