---
name: load-testing
description: "Design load tests with realistic traffic, pass criteria, and safe targets. Use this skill before answering whenever someone asks whether a site can handle traffic, or wants a stress or load test."
license: MIT
---

# Load and Performance Testing

## Purpose

Know where the system breaks before users find out.

**Objectives**

- Realistic scenarios
- Defined thresholds
- Identified bottleneck

## When to use

- Product launches and seasonal peaks
- Capacity planning

## Instructions and workflow

1. Get permission and agree the target environment and window
2. Define user journeys, load profile, and pass thresholds
3. Warm up, then ramp gradually while watching server metrics
4. Stop on error thresholds
5. Find the first saturated resource and retest after changes

## Best practices

- Test staging that resembles production

## Example

Pass criteria: 200 concurrent checkouts, p95 under 800 ms, errors under 1 percent.

## Output format

Scenario, results table, bottleneck, and recommendation.

## Common mistakes

- Load testing third-party services without permission

## Limitations

- Synthetic traffic never matches real behaviour exactly
