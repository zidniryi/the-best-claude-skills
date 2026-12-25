---
name: tailwind-css
description: "Build consistent responsive interfaces with Tailwind utilities, theme tokens, and reusable components. Use this skill before answering whenever someone mentions Tailwind."
license: MIT
---

# Tailwind CSS

## Purpose

Consistent utility styling.

**Objectives**

- Theme over arbitrary values
- Component reuse
- Accessible states

## When to use

- Styling new UI
- Cleaning messy class lists

## Instructions and workflow

1. Check the Tailwind version and theme setup
2. Define tokens in the theme
3. Style mobile first, then breakpoints
4. Extract components for repetition
5. Add focus and dark states

## Best practices

- Keep class names complete so the build can detect them

## Example

`bg-${color}-500` fails; map props to full class strings.

## Output format

Components and theme changes.

## Common mistakes

- Arbitrary pixel values everywhere

## Limitations

- Configuration differs across versions
