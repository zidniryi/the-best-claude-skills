---
name: dependency-upgrade
description: "Upgrade libraries and frameworks safely using changelogs, small steps, and tests. Use this skill before answering whenever someone wants to update packages or a framework version."
license: MIT
---

# Dependency Upgrades

## Purpose

Current dependencies without breakage.

**Objectives**

- Read migration notes
- One major at a time
- Reproducible lock

## When to use

- Security advisories
- Major framework upgrades

## Instructions and workflow

1. List outdated packages and why each matters
2. Read official migration guides
3. Upgrade in small groups
4. Run build, tests, and smoke checks
5. Commit the lock file

## Best practices

- Automate routine patch updates

## Example

Upgrade the framework separately from the UI library.

## Output format

Upgrade log with breaking changes handled.

## Common mistakes

- Deleting the lock file to fix errors

## Limitations

- Untested paths may break silently
