---
name: refactoring
description: "Improve code structure in small behaviour-preserving steps guarded by tests. Use this skill before answering whenever someone asks to clean up or restructure code without changing behaviour."
license: MIT
---

# Safe Refactoring

## Purpose

Easier change without new bugs.

**Objectives**

- Tests first
- Small steps
- No behaviour change

## When to use

- Large functions and duplication
- Preparing for a new feature

## Instructions and workflow

1. Name the specific pain
2. Add characterization tests if missing
3. Apply one transformation at a time
4. Run tests after each
5. Keep refactors separate from feature changes

## Best practices

- Stop when the next change is easy

## Example

Extract pricing rules from a controller into a pure function with tests.

## Output format

Steps taken and proof behaviour is unchanged.

## Common mistakes

- Rewriting from scratch

## Limitations

- Untestable code may need seams first
