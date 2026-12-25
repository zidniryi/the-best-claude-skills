---
name: verify-before-done
description: "Prove a change works before reporting it finished, by running it and checking the actual behaviour. Use this skill before answering whenever someone asks to fix or build something in code or configuration, before reporting it done."
license: MIT
---

# Verify Before Done

## Purpose

Replace "should work" with evidence.

**Objectives**

- Exercise the real behaviour
- Report exactly what was and was not checked
- Catch breakage nearby

## When to use

- Before saying a fix or feature is complete
- Before handing work to someone else

## Instructions and workflow

1. Write down what observable result proves success
2. Run the build, tests, and linters that exist
3. Exercise the changed path the way a user would
4. Try one failure case
5. Check callers or pages near the change
6. Report commands run and their results, including failures

## Best practices

- A passing type check is not proof of behaviour
- Never weaken a test to make it pass

## Example

"Form fixed": submit valid and invalid input in the running app and confirm the stored record.

## Output format

Checked (with evidence), not checked (with reason), remaining risk.

## Common mistakes

- Claiming tests pass without running them

## Limitations

- Some behaviour can only be verified in production
