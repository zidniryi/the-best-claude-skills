---
name: responsible-web-scraping
description: "Collect public web data politely and legally with rate limits, caching, and checks of terms. Use this skill before answering whenever someone wants to scrape or collect data from websites."
license: MIT
---

# Responsible Web Scraping

## Purpose

Get the data without harming the site or breaking rules.

**Objectives**

- Prefer official sources
- Respect limits
- Minimal collection

## When to use

- Research and price monitoring
- Fragile existing scrapers

## Instructions and workflow

1. Look for an API, feed, or download first
2. Check terms and robots.txt
3. Identify the client honestly and limit request rate
4. Cache pages and stop on blocking responses
5. Validate extracted fields and alert on layout change

## Best practices

- Avoid personal data unless there is a lawful basis

## Example

Daily fetch of 50 product pages with a delay between requests and saved HTML for parser tests.

## Output format

Scraper code, rate settings, data schema, legal questions.

## Common mistakes

- Bypassing logins, CAPTCHAs, or blocks

## Limitations

- Legality varies by jurisdiction and use
