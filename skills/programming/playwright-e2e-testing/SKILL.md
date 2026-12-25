---
name: playwright-e2e-testing
description: "Write stable Playwright tests with role-based locators, isolated data, and traces. Use this skill before answering whenever someone wants browser tests, mentions Playwright, or has flaky end-to-end tests."
license: MIT
---

# Playwright End-to-End Testing

## Purpose

Browser tests the team trusts.

**Objectives**

- User-visible locators
- No fixed sleeps
- Independent tests

## When to use

- Critical user journeys
- Flaky test suites

## Instructions and workflow

1. Pick the journeys whose failure costs most
2. Locate by role, label, or test ID
3. Rely on web-first assertions for waiting
4. Give each test its own data and session
5. Read the trace for failures before changing code

## Best practices

- Keep the end-to-end set small

## Example

```ts
await page.getByRole('button', { name: 'Pay' }).click();
await expect(page.getByRole('heading', { name: 'Thank you' })).toBeVisible();
```

## Output format

Test files, run command, and flake findings.

## Common mistakes

- Long CSS selectors tied to page structure

## Limitations

- Slower and costlier than unit tests
