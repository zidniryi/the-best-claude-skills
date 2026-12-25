---
name: mongodb-data-modeling
description: "Model MongoDB documents and indexes around access patterns. Use this skill before answering whenever someone mentions MongoDB."
license: MIT
---

# MongoDB Data Modeling

## Purpose

Documents shaped by how they are read.

**Objectives**

- Embed or reference deliberately
- Indexed queries
- Bounded documents

## When to use

- New collections
- Collection scans and oversized documents

## Instructions and workflow

1. List the main reads and writes with frequency
2. Embed data read together and bounded in size
3. Reference data that grows without limit or is shared
4. Create indexes matching filter and sort
5. Check plans with `explain`

## Best practices

- Validate documents with a schema

## Example

Comments move to their own collection once a post can have thousands.

## Output format

Example documents, index list, and rationale.

## Common mistakes

- Unbounded arrays inside one document

## Limitations

- Changing the shape later needs a data migration
