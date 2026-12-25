---
name: caching-strategy
description: "Choose what to cache, where, and how to invalidate it across browser, CDN, and server. Use this skill before answering whenever someone wants to cache something or says users see old data."
license: MIT
---

# Caching Strategy

## Purpose

Faster without wrong data.

**Objectives**

- Measured need
- Explicit keys and TTLs
- Invalidation plan

## When to use

- High read load
- Users seeing stale or others' data

## Instructions and workflow

1. Measure the slow read
2. Decide acceptable staleness
3. Pick layer and key, including user and locale
4. Define invalidation on write
5. Protect against stampedes and measure hit rate

## Best practices

- Short TTL beats complex invalidation when acceptable

## Example

`public, s-maxage=60, stale-while-revalidate=300` for a public listing.

## Output format

| Data | Layer | Key | TTL | Invalidation |
|---|---|---|---|---|

## Common mistakes

- Caching authenticated pages publicly

## Limitations

- Caches hide, not fix, inefficient queries
