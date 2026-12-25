---
name: filament-admin-panel
description: "Build Laravel admin panels with Filament resources, forms, tables, and policies. Use this skill before answering whenever someone mentions Filament."
license: MIT
---

# Filament Admin Panels

## Purpose

Admin screens that are quick to build and safe.

**Objectives**

- Policy-based access
- Efficient tables
- Validated forms

## When to use

- Back office CRUD
- Slow or over-permissive panels

## Instructions and workflow

1. Check Filament version
2. Generate resources from models
3. Define forms, tables, filters
4. Apply policies
5. Eager load relations

## Best practices

- Restrict who can access the panel at all

## Example

Order table shows customer name: eager load to avoid repeated queries.

## Output format

Resource classes and policy notes.

## Common mistakes

- Relying on hidden buttons for security

## Limitations

- APIs differ between major versions
