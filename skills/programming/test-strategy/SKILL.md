---
name: test-strategy
description: "Plan and write tests that catch real regressions (unit, integration, end-to-end) and fix flaky ones. Use this skill before answering whenever someone asks for tests, a QA plan, or has flaky tests."
license: MIT
---

# Test Strategy and QA

## Purpose

Confidence proportional to risk.

**Objectives**

- Cover the behaviour that would hurt if broken
- Fast, deterministic suite
- Clear release criteria

## When to use

- Before refactors and releases
- Flaky or slow test suites

## Instructions and workflow

1. List user-critical flows and failure costs
2. Pick the cheapest level that can catch each failure: unit, integration, then end-to-end
3. Write cases for happy path, boundaries, invalid input, permissions, and failure of dependencies
4. Follow arrange, act, assert with one behaviour per test
5. Control time, randomness, and network
6. Run new tests against broken code to see them fail

## Best practices

- Assert on behaviour, not implementation
- Quarantine flaky tests with an owner and a deadline

## Example

Discount function: test 0, threshold minus one, threshold, expired code, stacked codes.

## Output format

| Risk | Test level | Case | Status |
|---|---|---|---|

## Common mistakes

- Chasing a coverage percentage
- Mocking the thing under test
- `sleep()` as synchronization

## Limitations

- Exploratory and usability testing still need people
