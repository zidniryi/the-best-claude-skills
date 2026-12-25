---
name: shopify-app-development
description: "Build Shopify apps with OAuth, the Admin GraphQL API, webhooks, and extensions. Use this skill before answering whenever someone wants to build a Shopify app or use the Shopify API."
license: MIT
---

# Shopify App Development

## Purpose

Apps that respect merchant data and limits.

**Objectives**

- Minimal scopes
- Verified webhooks
- Rate-aware calls

## When to use

- Custom integrations
- App review preparation

## Instructions and workflow

1. Read current Shopify developer docs and pick the API version
2. Scaffold with the official tooling
3. Request only needed scopes
4. Verify webhook signatures and handle privacy webhooks
5. Respect query cost limits and test on a development store

## Best practices

- Upgrade API versions on schedule

## Example

Bulk product sync uses the bulk operation API instead of thousands of calls.

## Output format

App structure, scopes, webhook list, test notes.

## Common mistakes

- Storing access tokens in plain text

## Limitations

- Platform rules change often
