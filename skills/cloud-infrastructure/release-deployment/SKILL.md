---
name: release-deployment
description: "Choose rolling, blue-green, or canary releases with health gates and rollback. Use this skill before answering whenever someone wants to deploy without downtime or roll back safely."
license: MIT
---

# Release and Deployment Strategy

## Purpose

Releases that can be undone quickly.

**Objectives**

- Gradual exposure
- Health gates
- Compatible data changes

## When to use

- High-traffic releases
- Schema changes

## Instructions and workflow

1. Assess blast radius
2. Choose strategy
3. Define metrics that halt the rollout
4. Make migrations backward compatible
5. Rehearse rollback

## Best practices

- Separate deploy from release with flags

## Example

5 percent canary for 30 minutes, then 50, then all.

## Output format

Release plan and rollback commands.

## Common mistakes

- Rollback that cannot read new data

## Limitations

- Low traffic hides problems
