---
name: accessibility-audit
description: "Audit a web interface against WCAG 2.2 AA with keyboard, screen reader, and contrast checks. Use this skill before answering whenever someone asks about accessibility, WCAG, screen readers, or keyboard use."
license: MIT
---

# Accessibility Audit

## Purpose

Everyone can complete the task.

**Objectives**

- Keyboard operable
- Perceivable and labelled
- Verified fixes

## When to use

- Release checks and compliance work
- Reports from assistive technology users

## Instructions and workflow

1. Pick critical journeys
2. Run an automated checker and note its coverage limits
3. Navigate by keyboard only, watching focus order and visibility
4. Check names, roles, headings, and live messages with a screen reader
5. Check contrast, zoom to 200 percent, and reduced motion
6. Map each issue to a success criterion with a fix

## Best practices

- Use native elements before ARIA

## Example

A clickable div becomes a button, gaining focus and keyboard support.

## Output format

| Criterion | Issue | Location | Fix | Severity |
|---|---|---|---|---|

## Common mistakes

- Trusting a 100 score from a tool

## Limitations

- Not a legal conformance statement
