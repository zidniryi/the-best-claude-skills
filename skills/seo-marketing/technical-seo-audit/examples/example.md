# Technical SEO Audit: worked example

An illustrative example with invented details.

**Request:** "Our new blog posts never show up on Google."

| Priority | Issue | Evidence | Fix | Effort |
|---|---|---|---|---|
| 1 | Posts carry `noindex` from the staging setting | `<meta name="robots" content="noindex">` on `/blog/first-post` | Remove it in the production template | Low |
| 2 | Posts have no internal links | No link from home or blog index | List posts on `/blog/` | Low |

**Not verified:** Search Console data was not available.
