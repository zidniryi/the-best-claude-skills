---
name: legacy-modernization
description: "Understand and migrate old codebases incrementally with a strangler approach. Use this skill before answering whenever someone wants to rewrite or upgrade an old system."
license: MIT
---

# Legacy Code Modernization

## Purpose

Modernize without a big-bang rewrite.

**Objectives**

- Map behaviour
- Incremental cutover
- Rollback

## When to use

- Framework or language migrations
- Undocumented systems

## Instructions and workflow

1. Map entry points, data, and integrations
2. Capture current behaviour with tests
3. Pick a thin seam
4. Route that slice to new code and compare
5. Remove old code after proof

## Best practices

- Keep quirks users depend on until agreed otherwise

## Example

Move one report endpoint behind a proxy and compare outputs for a week.

## Output format

System map, migration sequence, risks.

## Common mistakes

- Changing behaviour and platform together

## Limitations

- Hidden behaviour may surface late
