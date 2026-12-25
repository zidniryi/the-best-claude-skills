---
name: laravel-livewire
description: "Build reactive Laravel interfaces with Livewire components, validation, and efficient updates. Use this skill before answering whenever someone mentions Livewire."
license: MIT
---

# Laravel Livewire

## Purpose

Interactive pages without a separate frontend.

**Objectives**

- Small components
- Secure properties
- Few requests

## When to use

- Forms, tables, filters
- Laggy typing or state bugs

## Instructions and workflow

1. Check the Livewire version
2. Keep public properties minimal
3. Validate and authorize in every action
4. Debounce or defer input
5. Paginate large lists

## Best practices

- Treat public properties as user input

## Example

A user changes a public record ID in the browser: authorize inside the action or lock the property.

## Output format

Component class, view, tests.

## Common mistakes

- Loading large collections into public properties

## Limitations

- Highly interactive interfaces may need a JavaScript framework
