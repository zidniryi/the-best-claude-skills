---
name: log-analysis
description: "Investigate server and application logs to find error patterns and timelines. Use this skill before answering whenever someone shares server or app logs and asks what went wrong."
license: MIT
---

# Log Analysis

## Purpose

A timeline with evidence.

**Objectives**

- Filtered scope
- Correlated sources
- Redacted output

## When to use

- Outage investigation
- Error spikes

## Instructions and workflow

1. Define time window and time zone
2. Filter by level, request ID, host
3. Group similar errors and count
4. Correlate with deploys
5. State cause and confidence

## Best practices

- Find the first error, not the loudest

## Example

```bash
journalctl -u app --since "1 hour ago" -p err
```

## Output format

Timeline, top errors, likely cause.

## Common mistakes

- Pasting secrets from logs

## Limitations

- Missing logs leave gaps
