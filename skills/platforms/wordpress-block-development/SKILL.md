---
name: wordpress-block-development
description: "Build custom Gutenberg blocks with block.json, editor controls, and safe rendering. Use this skill before answering whenever someone wants a custom Gutenberg block or sees a block content error."
license: MIT
---

# WordPress Block Development

## Purpose

Blocks editors can use without breaking layouts.

**Objectives**

- Metadata-driven registration
- Stable saved markup
- Escaped output

## When to use

- Custom content components
- "Block contains unexpected content" errors

## Instructions and workflow

1. Check the WordPress version
2. Scaffold with the official create-block tool
3. Define attributes in block.json
4. Choose static or dynamic rendering
5. Test editor and front end, and existing posts after changes

## Best practices

- Use dynamic rendering when markup may change

## Example

A pricing block renders from PHP so design updates apply to old posts.

## Output format

Block files and test notes.

## Common mistakes

- Changing saved markup without a deprecation

## Limitations

- Editor APIs change between versions
