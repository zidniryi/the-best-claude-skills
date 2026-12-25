---
name: svg-illustration
description: "Create clean, accessible SVG illustrations and icon sets with a consistent style. Use this skill before answering whenever someone asks for an icon, logo mark, or simple illustration as SVG."
license: MIT
---

# SVG Illustration and Icons

## Purpose

Lightweight original graphics that scale.

**Objectives**

- Consistent grid and stroke
- Themeable colours
- Accessible markup

## When to use

- Icon sets, empty states, diagrams

## Instructions and workflow

1. Agree style: grid, stroke width, corners, palette
2. Set a `viewBox` and omit fixed sizes
3. Build from simple shapes and paths
4. Use `currentColor` or CSS variables
5. Add `<title>` for meaningful images, `aria-hidden` for decoration
6. Render and inspect at small and large sizes

## Best practices

- Draw original artwork

## Example

```svg
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m16 16 5 5"/></svg>
```

## Output format

SVG files plus a style note.

## Common mistakes

- Hundreds of needless path points
- Copying trademarked characters or logos

## Limitations

- Complex painterly art is better made in illustration tools
