---
name: prisma-orm
description: "Model data, run migrations, and write efficient queries with Prisma. Use this skill before answering whenever someone mentions Prisma."
license: MIT
---

# Prisma ORM

## Purpose

Typed database access without surprises.

**Objectives**

- Reviewed migrations
- Efficient queries
- One client instance

## When to use

- Schema changes
- Slow or repeated queries

## Instructions and workflow

1. Check the Prisma version and database
2. Update the schema and generate a migration
3. Read the generated SQL before applying
4. Select only needed fields and avoid queries in loops
5. Use transactions for related writes

## Best practices

- Never reset a database that holds real data

## Example

A renamed field may generate drop and add; edit the SQL to rename.

## Output format

Schema diff, migration SQL, and query code.

## Common mistakes

- Creating a new client on every request

## Limitations

- Some database features need raw SQL
