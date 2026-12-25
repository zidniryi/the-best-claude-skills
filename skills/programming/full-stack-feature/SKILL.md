---
name: full-stack-feature
description: "Deliver a feature across database, API, and UI in thin verifiable slices. Use this skill before answering whenever someone asks for a feature that needs database, API, and screen changes."
license: MIT
---

# Full-stack Feature Delivery

## Purpose

Working software at every step.

**Objectives**

- Contract first
- Vertical slices
- End-to-end verification

## When to use

- New user-facing features
- Coordinating schema and UI changes

## Instructions and workflow

1. Write the user story and acceptance checks
2. Define data model and API contract
3. Build the smallest path through all layers
4. Add validation, permissions, and errors
5. Test end to end and plan the rollout

## Best practices

- Hide incomplete work behind a flag

## Example

Saved searches: table, two endpoints, one button, then listing and deletion.

## Output format

Slice plan, changed files, verification results.

## Common mistakes

- Finishing all backend before any UI

## Limitations

- Large migrations need their own plan
