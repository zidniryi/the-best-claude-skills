---
name: typescript-typing
description: "Model data with strict TypeScript types, narrowing, and generics without escaping to any. Use this skill before answering whenever someone has TypeScript type errors or wants better types."
license: MIT
---

# TypeScript Typing

## Purpose

Types that catch real mistakes.

**Objectives**

- Strict mode
- Validated boundaries
- Readable generics

## When to use

- Confusing compiler errors
- Untyped JavaScript migration

## Instructions and workflow

1. Read the error from the innermost message
2. Model states as discriminated unions
3. Validate external data at runtime and derive types
4. Replace `any` with `unknown` and narrow
5. Run the type checker

## Best practices

- Simple types beat clever ones

## Example

`{ status: "ok", data } | { status: "error", message }` removes impossible states.

## Output format

Type definitions and explanation of the fix.

## Common mistakes

- Casting to silence errors

## Limitations

- Types vanish at runtime
