---
name: monitoring-alerting
description: "Set up metrics, logs, uptime checks, and actionable alerts based on user impact. Use this skill before answering whenever someone wants alerts or uptime checks, or gets too many useless alerts."
license: MIT
---

# Server Monitoring and Alerting

## Purpose

Know about problems before users report them.

**Objectives**

- Golden signals
- Few, actionable alerts
- Runbooks

## When to use

- New services; alert fatigue

## Instructions and workflow

1. Define user journeys and service objectives
2. Collect latency, traffic, errors, saturation
3. Add external uptime and certificate expiry checks
4. Alert on symptoms with severity and owner
5. Link each alert to a runbook and test it fires

## Best practices

- Delete alerts nobody acts on

## Example

Replace "CPU 80%" with "checkout error rate above 2% for 5 minutes".

## Output format

Metric list, alert rules, runbooks.

## Common mistakes

- Logging secrets or personal data

## Limitations

- Tooling costs grow with cardinality
