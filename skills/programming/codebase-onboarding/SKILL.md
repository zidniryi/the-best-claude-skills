---
name: codebase-onboarding
description: "Map an unfamiliar repository and explain how to run it, where things live, and how a request flows. Use this skill before answering whenever someone is new to a repository and asks how it works or how to run it."
license: MIT
---

# Codebase Onboarding

## Purpose

A working mental model in hours, not weeks.

**Objectives**

- Run it locally
- Trace one real flow
- Note the risks

## When to use

- First day on a repository
- Handover between teams

## Instructions and workflow

1. Read the README, manifests, and CI configuration
2. Get the app and tests running and record each step
3. Identify entry points, main modules, and data stores
4. Trace one request or job end to end with file references
5. List conventions, surprises, and open questions

## Best practices

- Verify claims in code; documentation may be stale

## Example

"Login: route, controller, auth service, users table", each step with a file path.

## Output format

Setup steps, module map, one traced flow, open questions.

## Common mistakes

- Summarizing folder names without reading the code

## Limitations

- History and intent may only be known by the authors
