---
name: astro-site-development
description: "Build fast content and marketing sites with Astro, content collections, and islands. Use this skill before answering whenever someone mentions Astro."
license: MIT
---

# Astro Site Development

## Purpose

Ship HTML first and JavaScript only where interaction needs it.

**Objectives**

- Typed content with schema validation
- Minimal client-side JavaScript
- Correct static vs on-demand rendering per route

## When to use

- Marketing sites, blogs, documentation
- Adding React, Vue, or Svelte islands to static pages

## Instructions and workflow

1. Check Astro version, adapter, and output mode
2. Model content as collections with a schema
3. Build shared layouts handling title, description, canonical, and social tags
4. Use `.astro` components by default; add a framework island only for interactivity
5. Choose the lightest directive: none, `client:visible`, `client:idle`, then `client:load`
6. Optimize images with the built-in image tooling
7. Run the production build and inspect emitted HTML

## Best practices

- Configure `site` so canonical URLs and sitemaps are correct
- Keep secrets in server code only

## Example

A pricing toggle needs JS: make only the toggle an island with `client:visible`; the pricing table stays static.

## Output format

Route list with render mode, islands used with their directive, and build result.

## Common mistakes

- `client:load` everywhere
- Reading request headers on a prerendered page

## Limitations

- Highly interactive dashboards may suit an SPA framework better
