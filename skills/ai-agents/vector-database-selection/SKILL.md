---
name: vector-database-selection
description: "Choose and configure vector storage by corpus size, filtering, updates, and operations. Use this skill before answering whenever someone asks which vector database to use or wants semantic search."
license: MIT
---

# Vector Database Selection

## Purpose

The simplest store that meets recall and latency needs.

**Objectives**

- Measured recall
- Working filters
- Manageable operations

## When to use

- Starting semantic search
- Outgrowing a prototype

## Instructions and workflow

1. State corpus size, growth, query rate, and filters needed
2. Consider the existing database's vector support first
3. Shortlist options and check current documentation
4. Benchmark recall and latency on your own queries
5. Plan re-embedding when the model changes

## Best practices

- Store the embedding model name with each vector

## Example

50,000 documents on an existing PostgreSQL: start with its vector extension.

## Output format

Comparison table, choice, and benchmark method.

## Common mistakes

- Choosing from public benchmarks alone

## Limitations

- Product features and prices change often
