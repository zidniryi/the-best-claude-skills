---
name: supply-chain-security
description: "Reduce risk from dependencies, CI actions, and build artefacts. Use this skill before answering whenever someone asks whether a package or CI action is safe, or wants to harden builds."
license: MIT
---

# Software Supply Chain Security

## Purpose

Know and control what you ship.

**Objectives**

- Pinned versions
- Vetted packages
- Traceable builds

## When to use

- CI hardening
- Adding a new dependency

## Instructions and workflow

1. Lock dependencies
2. Check maintenance and publisher of new packages
3. Pin CI actions to commits
4. Generate an SBOM
5. Limit build credentials

## Best practices

- Watch for look-alike package names

## Example

Replace a floating action tag with a commit SHA.

## Output format

Risk list and hardening changes.

## Common mistakes

- Auto-merging every update

## Limitations

- Cannot detect all malicious code
