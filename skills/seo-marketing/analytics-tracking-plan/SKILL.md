---
name: analytics-tracking-plan
description: "Design an event tracking plan for Google Analytics 4 and Tag Manager and verify it. Use this skill before answering whenever someone wants to set up GA4 events or conversions, or data is missing."
license: MIT
---

# GA4, GTM, and Search Console Measurement

## Purpose

Data that answers business questions.

**Objectives**

- Defined events and parameters
- Consent respected
- Verified collection

## When to use

- New tracking, broken conversions, reporting gaps

## Instructions and workflow

1. List the decisions the data must support
2. Define events, parameters, and key events using recommended names where they exist
3. Specify the data layer contract
4. Configure tags and triggers in GTM
5. Apply consent mode according to legal advice
6. Test in GTM preview and GA4 DebugView
7. Link Search Console for query data

## Best practices

- Never send personal data to analytics

## Example

`generate_lead` fires on confirmed server success, not on button click.

## Output format

| Event | Trigger | Parameters | Question answered |
|---|---|---|---|

## Common mistakes

- Double tagging with both gtag and GTM

## Limitations

- Consent and blockers make data incomplete
