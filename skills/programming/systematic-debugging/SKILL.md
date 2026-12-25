---
name: systematic-debugging
description: "Find the root cause of a bug, failing test, or crash through reproduction and hypothesis testing before changing code. Use this skill before answering whenever someone says something is broken, erroring, or behaving strangely."
license: MIT
---

# Systematic Debugging

## Purpose

Replace guess-and-patch with evidence.

**Objectives**

- Reproduce the failure reliably
- Identify the root cause, not the symptom
- Prove the fix with a test that failed before it

## When to use

- Errors, stack traces, failing CI, intermittent behaviour
- A previous fix did not hold

## Instructions and workflow

1. Capture expected vs actual behaviour, exact error text, and environment
2. Reproduce with the smallest possible input; if impossible, add logging and collect evidence first
3. Check what changed recently: commits, dependencies, config, data
4. List 2-3 hypotheses and the observation that would disprove each
5. Test one hypothesis at a time; bisect history or input when stuck
6. Trace the bad value back to where it originates and fix it there
7. Write a regression test, apply the fix, confirm red then green
8. Search for the same pattern elsewhere

## Best practices

- Read the whole stack trace, including the innermost cause
- Change one variable per experiment
- After three failed fixes, question the assumption behind all of them

## Example

"Checkout sometimes charges twice." Reproduce with a double click and a slow network; logs show two POSTs with different request IDs; root cause is no idempotency key, not the button. Fix server-side, add a concurrent-request test.

## Output format

```markdown
**Symptom:**
**Reproduction:**
**Root cause:** (with evidence)
**Fix:**
**Regression test:**
**Other places at risk:**
```

## Common mistakes

- Adding a try/catch or retry that hides the failure
- Fixing where it crashed rather than where the bad state began
- Declaring success without rerunning the reproduction

## Limitations

- Heisenbugs and hardware faults may need profilers or production traces

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
