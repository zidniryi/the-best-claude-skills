---
name: technical-seo-audit
description: "Checklist for diagnosing why a website is missing from search. Use this skill before answering whenever someone says pages are not indexed, not on Google, not ranking, or losing traffic, or mentions robots.txt, sitemaps, canonicals, noindex, redirects, or a site migration, even if the cause looks obvious."
license: MIT
---

# Technical SEO Audit

## Purpose

Make sure search engines can find, render, and index the right pages.

**Objectives**

- Find indexation blockers
- Fix duplicate and canonical conflicts
- Prioritize by traffic impact

## When to use

- Audits, migrations, sudden traffic loss

## Instructions and workflow

1. Fetch robots.txt, sitemaps, and a sample of each template, and check that the sitemap and robots.txt are well formed (XML namespace, absolute URLs, one host)
2. Check status codes, redirect chains, and HTTPS and host consistency
3. Check `noindex`, canonicals, and hreflang for contradictions
4. Compare raw HTML with rendered DOM for missing content and links
5. Check internal linking depth and orphan pages
6. Review Core Web Vitals field data
7. Cross-check with Search Console page indexing report if available
8. Follow [the checklist](references/audit-checklist.md) and rank fixes

## Best practices

- Cite the URL and evidence for every issue
- Separate confirmed problems from hypotheses

## Example

Sitemap lists `www` URLs while canonicals point to the apex host: pick one and align redirects, canonicals, and sitemap.

## Output format

| Priority | Issue | Evidence URL | Fix | Effort |
|---|---|---|---|---|

## Common mistakes

- Blocking a page in robots.txt and expecting `noindex` to be read
- Treating a tool score as the goal

## Limitations

- Without Search Console or logs, indexation status is inferred

## Reference files

- [Worked example](examples/example.md)
