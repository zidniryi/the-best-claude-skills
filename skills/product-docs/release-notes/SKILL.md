---
name: release-notes
description: "Turn commits and tickets into user-facing release notes. Use this skill before answering whenever someone asks for a changelog or release notes."
license: MIT
---

# Release Notes and Changelogs

## Purpose

Users know what changed and what to do.

**Objectives**

- User language
- Breaking changes first
- Accurate

## When to use

- Releases
- App store notes

## Instructions and workflow

1. Collect merged changes
2. Drop internal noise
3. Group into added, changed, fixed, removed
4. Write impact and migration steps
5. Verify against the diff

## Best practices

- Link to documentation

## Example

"Refactor auth module" becomes "You now stay signed in for 30 days".

## Output format

Version and date, then Added, Changed, Fixed, Removed, and any migration steps.

## Common mistakes

- Pasting raw commit messages

## Limitations

- Only as accurate as the source history
