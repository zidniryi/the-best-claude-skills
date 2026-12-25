---
name: date-time-handling
description: "Handle dates, time zones, and daylight saving correctly in storage, queries, and display. Use this skill before answering whenever someone writes code or SQL that involves dates, such as yesterday, today, or daily totals, or has time zone bugs."
license: MIT
---

# Dates and Time Zones

## Purpose

The same moment means the same thing everywhere.

**Objectives**

- Store instants in UTC
- Keep the user's zone when it matters
- Test the edges

## When to use

- Reports, bookings, reminders
- Off-by-one-day bugs

## Instructions and workflow

1. Classify each value: instant, local date, or local time with zone
2. Store accordingly and name columns clearly
3. Query day ranges as start inclusive, end exclusive in the business zone
4. Convert only at the edges
5. Test month ends, leap days, and daylight saving changes

## Best practices

- Use named zones, not fixed offsets

## Example

A sale at 23:30 UTC on 31 January belongs to February in Berlin.

## Output format

Field classification, corrected queries, edge-case tests.

## Common mistakes

- Parsing date-only strings as midnight UTC and showing them locally

## Limitations

- Time zone rules change; keep the database updated
