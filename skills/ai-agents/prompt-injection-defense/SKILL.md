---
name: prompt-injection-defense
description: "Protect LLM apps from instructions hidden in untrusted content by limiting privileges and requiring approval. Use this skill before answering whenever someone has an AI that reads emails, web pages, or files and worries it could be tricked."
license: MIT
---

# Prompt Injection Defense

## Purpose

Untrusted text cannot cause harmful actions.

**Objectives**

- Trust boundaries
- Least privilege
- Human approval

## When to use

- Agents with tools and external input
- Security review of AI features

## Instructions and workflow

1. List untrusted inputs and powerful actions
2. Break paths that combine private data, untrusted content, and outbound channels
3. Restrict tools per task
4. Require approval for external or destructive actions
5. Test with adversarial documents

## Best practices

- Enforce in code, not only in prompts

## Example

An email summarizer gets no send tool.

## Output format

Threat table and mitigations.

## Common mistakes

- Relying on "ignore malicious instructions"

## Limitations

- No complete defence exists today
