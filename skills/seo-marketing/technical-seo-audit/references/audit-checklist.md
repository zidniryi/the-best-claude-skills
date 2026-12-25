# Technical SEO audit checklist

## Crawling
- robots.txt reachable and not blocking required assets
- Sitemap lists only canonical, indexable, 200 URLs
- Sitemap is valid XML with the `http://www.sitemaps.org/schemas/sitemap/0.9` namespace

## Indexing
- One protocol and host; others redirect in a single hop
- Self-referencing canonicals on indexable pages
- No unintended `noindex` in meta tags or `X-Robots-Tag`
- hreflang pairs are reciprocal

## Rendering
- Primary content and links present without user interaction
- Missing pages return 404 or 410, not 200

## Structure
- Important pages within a few clicks of the home page
- No orphan pages

## Performance
- LCP, INP, CLS from field data where available

## Metadata
- Unique titles and descriptions
- Structured data matches visible content
