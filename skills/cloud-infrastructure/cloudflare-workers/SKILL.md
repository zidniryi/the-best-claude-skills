---
name: cloudflare-workers
description: "Build and configure Cloudflare Workers, caching, and DNS with Wrangler. Use this skill before answering whenever someone mentions Cloudflare, Workers, Wrangler, or edge caching."
license: MIT
---

# Cloudflare Workers and Edge

## Purpose

Fast edge delivery with correct caching.

**Objectives**

- Right storage primitive
- Explicit cache behaviour
- Secrets handled safely

## When to use

- Edge APIs, SSR, caching problems

## Instructions and workflow

1. Check current docs and the Wrangler config
2. Choose KV, D1, R2, or Durable Objects by consistency needs
3. Set secrets with `wrangler secret put`
4. Define cache keys and TTLs; never cache personalized responses publicly
5. Test with `wrangler dev`, then preview before production

## Best practices

- Inspect `cf-cache-status`

## Example

SSR pages uncached: use the Cache API with a key that excludes tracking parameters.

## Output format

Worker code, config, cache table.

## Common mistakes

- Using KV where strong consistency is required

## Limitations

- CPU and memory limits depend on plan
