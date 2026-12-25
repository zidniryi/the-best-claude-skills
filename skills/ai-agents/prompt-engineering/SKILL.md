---
name: prompt-engineering
description: "Write and improve prompts and system prompts, testing changes against examples. Use this skill before answering whenever someone asks to write or improve a prompt, or says the output is inconsistent or off-format."
license: MIT
---

# Prompt Engineering

## Purpose

Communicate context and success criteria clearly.

**Objectives**

- State goal, audience, and constraints
- Show the output shape
- Improve by measurement

## When to use

- New system prompts; unreliable results

## Instructions and workflow

1. Collect real inputs, including hard ones, with what good looks like
2. Explain the situation and why the constraints exist
3. Separate instructions from data with clear delimiters
4. Add a few varied examples only if description is not enough
5. Specify output format and what to do when information is missing
6. Run the set, read failures, change one thing, rerun

## Best practices

- Say what to do rather than listing forbidden things
- Version prompts with the code

## Example

"Be concise" becomes "Reply in at most 3 sentences; the reader is on a phone and needs the next action first."

## Output format

Prompt, test cases, pass rate before and after.

## Common mistakes

- Tuning to one example
- Shouting in capitals instead of explaining

## Limitations

- Prompts do not transfer perfectly between models

## Reference files

- [Checklist](references/checklist.md)
- [Worked example](examples/example.md)
