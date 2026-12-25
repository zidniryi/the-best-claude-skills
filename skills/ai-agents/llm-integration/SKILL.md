---
name: llm-integration
description: "Integrate a language model API into an application with streaming, structured output, retries, caching, and cost control. Use this skill before answering whenever someone wants to call an AI model API from their app, stream replies, or get structured output."
license: MIT
---

# LLM Integration

## Purpose

Ship AI features that survive production.

**Objectives**

- Reliable parsing
- Graceful failure
- Predictable cost and latency

## When to use

- Adding chat, extraction, summarization, or classification

## Instructions and workflow

1. Check the provider's current docs for model IDs, limits, and pricing
2. Put calls behind one server-side module; never expose keys to clients
3. Use structured output or tool schemas and validate the result
4. Handle timeouts, rate limits with backoff, and refusals
5. Stream long responses; cache stable prompt prefixes where supported
6. Log tokens, latency, and errors; set budget alerts
7. Gate releases with an evaluation set

## Best practices

- Make the model configurable
- Minimize personal data sent

## Example

Invoice extraction: schema with nullable fields, validation that totals add up, human queue for mismatches.

## Output format

Integration module, schema, error-handling table, cost estimate with stated assumptions.

## Common mistakes

- Regex-parsing free text
- Hardcoding model facts from memory

## Limitations

- Outputs can be wrong while looking confident
