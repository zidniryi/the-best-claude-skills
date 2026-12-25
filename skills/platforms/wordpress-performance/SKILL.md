---
name: wordpress-performance
description: "Speed up slow WordPress sites by profiling plugins, queries, caching, and images. Use this skill before answering whenever someone says a WordPress site or its admin is slow."
license: MIT
---

# WordPress Performance

## Purpose

Find what is slow before installing more plugins.

**Objectives**

- Measured baseline
- Fewer heavy plugins
- Correct caching

## When to use

- Slow pages or wp-admin
- Poor page experience scores

## Instructions and workflow

1. Take a backup and work on staging
2. Measure server response and page load separately
3. Profile queries and plugin cost with a tool such as Query Monitor
4. Fix the largest cause: query, plugin, image, or missing cache
5. Add page and object caching, then re-measure

## Best practices

- One caching solution, not several stacked

## Example

A related-posts plugin runs hundreds of queries per page: replace or cache it.

## Output format

| Cause | Evidence | Fix | Before | After |
|---|---|---|---|---|

## Common mistakes

- Caching cart or logged-in pages

## Limitations

- Shared hosting limits what can be tuned
