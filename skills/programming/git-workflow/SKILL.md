---
name: git-workflow
description: "Manage branches, commits, rebases, conflicts, and recovery without losing work. Use this skill before answering whenever someone has a merge conflict, a messy rebase, or lost commits."
license: MIT
---

# Git Workflow

## Purpose

Clean history and nothing lost.

**Objectives**

- Small commits
- Safe conflict resolution
- Recoverable mistakes

## When to use

- Conflicts and rebases
- Recovering deleted commits

## Instructions and workflow

1. Check status and current branch
2. Back up with a branch before rewriting
3. Understand both sides of each conflict
4. Build and test after resolving
5. Use `git reflog` to recover

## Best practices

- Ask before force pushing shared branches

## Example

```bash
git branch backup/before-rebase && git rebase main
```

## Output format

Commands run, their effect, and how to undo.

## Common mistakes

- Resolving by picking one side blindly

## Limitations

- Untracked deleted files are not in reflog
