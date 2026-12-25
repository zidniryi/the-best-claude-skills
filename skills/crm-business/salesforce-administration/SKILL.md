---
name: salesforce-administration
description: "Configure Salesforce objects, permissions, flows, and reports safely in a sandbox. Use this skill before answering whenever someone mentions Salesforce objects, flows, permissions, or reports."
license: MIT
---

# Salesforce Administration

## Purpose

Reliable configuration without breaking users.

**Objectives**

- Sandbox first
- Least privilege
- Documented automation

## When to use

- New fields and flows
- Access or report problems

## Instructions and workflow

1. Clarify the business process
2. Check existing fields and automation
3. Build in a sandbox
4. Use permission sets
5. Test bulk and edge cases, then deploy after approval

## Best practices

- One record-triggered flow path per purpose

## Example

Required-field rule that excludes integration users only when justified.

## Output format

Change list, test evidence, rollback.

## Common mistakes

- Editing production directly

## Limitations

- Features depend on edition
