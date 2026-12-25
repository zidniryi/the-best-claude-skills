---
name: figma-handoff
description: "Turn Figma designs into accurate implementation specs or code using auto layout, variables, and component mapping. Use this skill before answering whenever someone wants a Figma design turned into code or prepared for developers."
license: MIT
---

# Figma to Code Handoff

## Purpose

Match design intent without pixel guessing.

**Objectives**

- Reuse existing components
- Map variables to tokens
- Cover states and breakpoints

## When to use

- Implementing screens; preparing files for developers

## Instructions and workflow

1. Inspect the frame hierarchy, auto layout, and variables
2. Map each element to an existing code component
3. Translate auto layout to flex or grid
4. Export assets in correct formats
5. List missing states and ask the designer
6. Compare implementation screenshot with the frame

## Best practices

- Use design access tools such as a Figma MCP server when available instead of screenshots

## Example

A frame with 16px gap vertical auto layout maps to `flex flex-col gap-4`.

## Output format

Component mapping table, tokens used, open questions.

## Common mistakes

- Absolute positioning everything
- Creating duplicate components

## Limitations

- Prototypes do not specify every behaviour
