---
name: rust-development
description: "Write Rust with clear ownership, error types, and tests, and resolve borrow checker errors. Use this skill before answering whenever someone mentions Rust or a borrow checker error."
license: MIT
---

# Rust Development

## Purpose

Safe code without fighting the compiler.

**Objectives**

- Clear ownership
- Typed errors
- Linted

## When to use

- Borrow and lifetime errors
- New crates

## Instructions and workflow

1. Decide who owns each value
2. Borrow by default and clone deliberately
3. Use `Result` with meaningful error types
4. Test units and integration
5. Run clippy and fmt

## Best practices

- Restructure data before adding lifetimes everywhere

## Example

Collect keys first, then mutate the map, to end the overlapping borrow.

## Output format

Code and explanation of the ownership change.

## Common mistakes

- `unwrap()` on user input

## Limitations

- `unsafe` code needs expert review
