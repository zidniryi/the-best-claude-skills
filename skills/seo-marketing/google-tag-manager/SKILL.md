---
name: google-tag-manager
description: "Configure GTM containers with data layer, triggers, variables, and safe publishing. Use this skill before answering whenever someone mentions Tag Manager or tags firing twice."
license: MIT
---

# Google Tag Manager Implementation

## Purpose

Tags that fire once, correctly.

**Objectives**

- Named consistently
- Consent aware
- Previewed

## When to use

- New containers
- Double-counted conversions

## Instructions and workflow

1. Audit existing tags including hardcoded ones
2. Define data layer events
3. Create triggers and variables
4. Verify in preview mode
5. Publish with version notes after approval

## Best practices

- Avoid custom HTML from unknown sources

## Example

```js
window.dataLayer = window.dataLayer || [];
dataLayer.push({ event: "generate_lead", form_id: "quote" });
```

## Output format

Tag, trigger, variable list and test evidence.

## Common mistakes

- Publishing untested

## Limitations

- Ad blockers prevent some firing
