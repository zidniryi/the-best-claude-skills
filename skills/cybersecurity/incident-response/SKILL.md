---
name: incident-response
description: "Guide containment, investigation, recovery, and post-incident review for security or production incidents. Use this skill before answering whenever someone thinks they were hacked, leaked a key, or has a production emergency."
license: MIT
---

# Incident Response

## Purpose

Limit damage and learn from it.

**Objectives**

- Contain first, preserve evidence
- Communicate clearly
- Prevent recurrence

## When to use

- Leaked credential, compromised host, outage

## Instructions and workflow

1. Declare severity and assign an incident lead
2. Record a timeline from the first signal
3. Preserve logs and snapshots
4. Contain: revoke, rotate, isolate, with owner approval for disruptive actions
5. Eradicate, restore from known-good, monitor
6. Check notification obligations with legal
7. Write a blameless review with owned actions

## Best practices

- Rotate leaked secrets; deleting the commit is not enough

## Example

Key pushed to a public repo: revoke, issue new, review provider logs, then clean history.

## Output format

Timeline, impact, actions, follow-ups.

## Common mistakes

- Rebooting before collecting evidence

## Limitations

- Serious incidents need professional forensics

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
