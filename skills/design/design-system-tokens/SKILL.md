---
name: design-system-tokens
description: "Create or audit a design system with primitive and semantic tokens, component specs, and states. Use this skill before answering whenever someone wants a design system, design tokens, or consistent styles across a UI."
license: MIT
---

# Design Systems and Tokens

## Purpose

One source of truth for design and code.

**Objectives**

- Tokens named by role
- Components with all states
- Documented usage

## When to use

- Inconsistent UI; new component library; theming

## Instructions and workflow

1. Inventory existing colours, type, spacing, radii, shadows
2. Collapse into primitive scales
3. Define semantic tokens such as `color.text.muted`
4. Specify components: anatomy, variants, states, accessibility
5. Map tokens to code (CSS variables or platform theme)
6. Agree versioning and contribution rules

## Best practices

- Components consume semantic tokens only

## Example

14 greys become a 9-step scale and 5 semantic roles that flip for dark mode.

## Output format

```json
{ "color": { "text": { "default": { "$value": "{color.gray.900}" } } } }
```

## Common mistakes

- Naming tokens by hue
- Building components no product uses

## Limitations

- Adoption needs team process, not just files
