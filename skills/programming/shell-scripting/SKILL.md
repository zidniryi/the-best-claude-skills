---
name: shell-scripting
description: "Write safe, portable automation scripts with error handling and dry runs. Use this skill before answering whenever someone wants a Bash or PowerShell script."
license: MIT
---

# Bash and PowerShell Scripting

## Purpose

Scripts that stop on error.

**Objectives**

- Quoted variables
- Dry run for destructive actions
- Clear usage

## When to use

- Repetitive operations
- Fragile existing scripts

## Instructions and workflow

1. Identify target shell and platform
2. Enable strict error handling
3. Validate arguments
4. Add a dry-run mode before deleting or moving
5. Test with spaces and empty input

## Best practices

- Use a real language once logic grows

## Example

```bash
set -euo pipefail
rm -rf -- "${BUILD_DIR:?}/cache"
```

## Output format

Script with usage text and test notes.

## Common mistakes

- Unquoted paths and no check for empty variables before deleting

## Limitations

- Behaviour differs across shells and OS
