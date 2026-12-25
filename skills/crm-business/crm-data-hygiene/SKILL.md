---
name: crm-data-hygiene
description: "Clean and govern CRM data in HubSpot, Salesforce, Odoo, or spreadsheets with deduplication and field rules. Use this skill before answering whenever someone has duplicate or messy contacts, or is importing customer data."
license: MIT
---

# CRM Data Management

## Purpose

Trustworthy customer records.

**Objectives**

- Unique records
- Standard fields
- Ownership

## When to use

- Duplicates, imports, migrations

## Instructions and workflow

1. Export and back up
2. Profile completeness and duplicates
3. Define matching keys and merge precedence
4. Preview changes as a report
5. Apply in batches after approval
6. Add validation to prevent recurrence

## Best practices

- Never overwrite consent or opt-out fields

## Example

Match on normalized email, then phone plus company; review fuzzy matches manually.

## Output format

Before and after counts, merge rules, exceptions list.

## Common mistakes

- Merging without a backup

## Limitations

- Merges may be irreversible in some CRMs
