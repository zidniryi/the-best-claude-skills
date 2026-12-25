---
name: dotnet-development
description: "Build ASP.NET Core APIs with dependency injection, async, and Entity Framework practices. Use this skill before answering whenever someone mentions C#, .NET, ASP.NET, or Entity Framework."
license: MIT
---

# .NET Development

## Purpose

Idiomatic, responsive .NET services.

**Objectives**

- Async all the way
- Correct service lifetimes
- Safe queries

## When to use

- New APIs
- Deadlocks and slow EF queries

## Instructions and workflow

1. Check the target framework
2. Register services with correct lifetimes
3. Validate input models
4. Use projections and no-tracking for reads
5. Run tests

## Best practices

- Pass cancellation tokens

## Example

Replacing `.Result` with `await` removes a thread pool stall.

## Output format

Code changes and test output.

## Common mistakes

- Singleton depending on a scoped service

## Limitations

- Version differences matter
