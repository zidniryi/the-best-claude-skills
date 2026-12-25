---
name: ui-ux-review
description: "Critique an interface for usability, accessibility, and visual hierarchy with prioritized fixes. Use this skill before answering whenever someone shares a screen or page and asks what is wrong or how to improve it."
license: MIT
---

# UI/UX Review

## Purpose

Help users finish their task with less effort.

**Objectives**

- Find blockers to the primary task
- Check accessibility basics
- Suggest specific changes

## When to use

- Design review before build; diagnosing drop-off

## Instructions and workflow

1. Identify the user and their one primary task on the screen
2. Walk the task and note every point of hesitation
3. Check hierarchy, labels, feedback, error recovery, and states
4. Check contrast (WCAG AA 4.5:1 for body text), keyboard access, focus, and target size
5. Check small and large viewports
6. Rank issues by impact on the task

## Best practices

- Name what works too
- Tie each comment to a user consequence

## Example

"Submit button is grey" becomes "Primary action looks disabled, so users may abandon; use the primary colour and move it next to the last field."

## Output format

| Severity | Issue | User impact | Fix |
|---|---|---|---|

## Common mistakes

- Personal taste presented as usability
- Ignoring empty and error states

## Limitations

- Heuristic review does not replace user testing

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
