---
name: implementation-planning
description: "Turn a feature or change request into a step-by-step plan grounded in the actual code, with risks and checks. Use this skill before answering whenever someone asks for a plan first, or requests a change that spans several files."
license: MIT
---

# Implementation Planning

## Purpose

Find surprises before writing code.

**Objectives**

- Plan against real files, not assumptions
- Order steps so the system keeps working
- Surface decisions the requester must make

## When to use

- Changes across several files or services
- Unclear requests with more than one reasonable design
- Not for: one-line fixes

## Instructions and workflow

1. Restate the goal and how success will be checked
2. Read the code paths involved and name the files
3. List what already exists that can be reused
4. Write steps in an order where each can be verified
5. Note risks, data changes, and rollback
6. List open questions with a recommended answer for each

## Best practices

- Name the non-goals
- Keep the plan shorter than the change

## Example

"Add CSV export": reuse the existing report query, add one endpoint, stream rows, cap size, test with 100k rows.

## Output format

Goal, files affected, numbered steps with a check each, risks, open questions.

## Common mistakes

- Planning from file names without opening the files

## Limitations

- Plans change when the code reveals more
