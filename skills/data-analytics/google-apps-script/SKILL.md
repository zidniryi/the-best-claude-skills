---
name: google-apps-script
description: "Automate Google Sheets with formulas and Apps Script within quotas. Use this skill before answering whenever someone wants to automate Google Sheets or mentions Apps Script."
license: MIT
---

# Google Sheets and Apps Script

## Purpose

Reliable automation inside a spreadsheet.

**Objectives**

- Batch reads and writes
- Minimal permissions
- Safe triggers

## When to use

- Reports, reminders, imports
- Script timeouts

## Instructions and workflow

1. Define input and output sheets
2. Read ranges in one call and write in one call
3. Handle empty and bad rows
4. Add triggers deliberately
5. Test on a copy

## Best practices

- Log what a script changed

## Example

```javascript
const rows = sheet.getDataRange().getValues();
```

## Output format

Script, trigger setup, permissions needed.

## Common mistakes

- Calling the sheet once per cell

## Limitations

- Execution time and service quotas apply
