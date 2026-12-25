---
name: background-jobs
description: "Move slow or scheduled work into queues and cron jobs that are idempotent and observable. Use this skill before answering whenever someone needs queues or cron jobs, or a task runs twice or not at all."
license: MIT
---

# Background Jobs and Scheduling

## Purpose

Work finishes exactly as intended, even after crashes.

**Objectives**

- Idempotent jobs
- Bounded retries
- Visible failures

## When to use

- Slow requests
- Missed or doubled scheduled tasks

## Instructions and workflow

1. Define the job input as IDs rather than large objects
2. Make rerunning safe
3. Set timeout, retry with backoff, and a dead-letter destination
4. Prevent overlapping runs of schedules
5. Record start, finish, and failure
6. Alert when a schedule stops running

## Best practices

- State the time zone of every schedule

## Example

A nightly invoice job locks per date so a second start does nothing.

## Output format

Job code, schedule, retry policy, monitoring.

## Common mistakes

- Assuming a job runs only once

## Limitations

- Exactly-once delivery is rarely available
