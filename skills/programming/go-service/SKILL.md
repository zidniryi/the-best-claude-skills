---
name: go-service
description: "Write idiomatic Go services with context, error wrapping, and safe concurrency. Use this skill before answering whenever someone mentions Go or Golang code."
license: MIT
---

# Go Services

## Purpose

Simple and dependable Go.

**Objectives**

- Explicit errors
- Bounded goroutines
- Race-free code

## When to use

- New services
- Leaks and data races

## Instructions and workflow

1. Follow the module's existing layout
2. Pass context through I/O
3. Wrap errors with `%w`
4. Give every goroutine an exit path
5. Run `go vet` and `go test -race`

## Best practices

- Accept interfaces where consumed, return concrete types

## Example

A worker leak fixed by selecting on `ctx.Done()`.

## Output format

Code plus test and race detector results.

## Common mistakes

- Ignoring returned errors

## Limitations

- Race detector only sees executed paths
