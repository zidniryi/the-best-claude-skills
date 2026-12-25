---
name: firebase-development
description: "Build with Firebase auth, Firestore, and functions with secure rules and cost control. Use this skill before answering whenever someone mentions Firebase, Firestore, or permission-denied errors there."
license: MIT
---

# Firebase Development

## Purpose

Data only its owner can reach.

**Objectives**

- Tested security rules
- Query-shaped data
- Budget alerts

## When to use

- New app backend
- Permission denied or high bills

## Instructions and workflow

1. Model data around queries
2. Write rules that deny by default
3. Test rules in the emulator
4. Limit and paginate reads
5. Set budget alerts

## Best practices

- Never ship open test-mode rules

## Example

Users may read a document only when its owner field equals their ID.

## Output format

Data model, rules, tests.

## Common mistakes

- Listening to whole collections

## Limitations

- Complex reporting needs another store
