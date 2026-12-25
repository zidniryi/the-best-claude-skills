---
name: supabase-development
description: "Build with Supabase Postgres, auth, storage, and row level security. Use this skill before answering whenever someone mentions Supabase or row level security."
license: MIT
---

# Supabase Development

## Purpose

Postgres with safe client access.

**Objectives**

- RLS on exposed tables
- Migrations
- Server-only service key

## When to use

- New projects
- Empty results or data leaks

## Instructions and workflow

1. Write schema as migrations
2. Enable row level security
3. Write policies per operation
4. Test as anonymous and as two users
5. Index columns used by policies

## Best practices

- The service role key never reaches the browser

## Example

An empty result with no error often means a missing select policy.

## Output format

Migration SQL, policies, tests.

## Common mistakes

- Disabling RLS to fix an error

## Limitations

- Features evolve; check current docs
