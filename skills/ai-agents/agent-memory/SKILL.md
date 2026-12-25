---
name: agent-memory
description: "Design what an agent remembers across sessions, with expiry, correction, and privacy. Use this skill before answering whenever someone wants an assistant to remember things across chats, or says it keeps forgetting."
license: MIT
---

# Agent Memory

## Purpose

Useful recall without stale or private junk.

**Objectives**

- Selective writes
- Traceable entries
- User control

## When to use

- Personal assistants
- Repeated mistakes across sessions

## Instructions and workflow

1. Define what is worth remembering
2. Store one fact per entry with source and date
3. Retrieve by relevance
4. Update or delete contradictions
5. Let users view and erase

## Best practices

- Never store secrets

## Example

"Deploys only on weekdays" stored with who said it and when.

## Output format

Memory schema and write and read rules.

## Common mistakes

- Saving entire transcripts

## Limitations

- Retrieval may miss relevant entries
