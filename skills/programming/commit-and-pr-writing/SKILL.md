---
name: commit-and-pr-writing
description: "Write clear commit messages and pull request descriptions that explain why a change was made. Use this skill before answering whenever someone asks for a commit message or pull request description."
license: MIT
---

# Commit Messages and PR Descriptions

## Purpose

Help reviewers and future readers understand the change.

**Objectives**

- Subject that states the change
- Reason and impact
- How it was tested

## When to use

- Committing work
- Opening or updating a pull request

## Instructions and workflow

1. Read the full diff, not just recent edits
2. Split unrelated changes
3. Write an imperative subject under about 50 characters
4. Explain why in the body
5. In the PR add summary, changes, testing, and risks
6. Follow the repository's existing convention

## Best practices

- Mention breaking changes first

## Example

`fix(checkout): prevent double charge on retry`

## Output format

```markdown
## Summary
## Changes
## Testing
```

## Common mistakes

- "Update files" or a list of file names

## Limitations

- Cannot know intent that was never stated; ask
