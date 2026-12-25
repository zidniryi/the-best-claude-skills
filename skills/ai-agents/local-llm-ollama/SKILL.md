---
name: local-llm-ollama
description: "Run language models locally with Ollama, choosing model size and quantization for the hardware. Use this skill before answering whenever someone wants to run a model on their own machine, or mentions Ollama or offline AI."
license: MIT
---

# Local AI with Ollama

## Purpose

A local setup that fits the machine and the task.

**Objectives**

- Right-sized model
- Verified performance
- Safe network exposure

## When to use

- Sensitive data that must stay local; offline prototypes

## Instructions and workflow

1. Check RAM, VRAM, and disk
2. Choose a model and quantization that fit with headroom; check its licence
3. Pull and run with `ollama pull` and `ollama run`
4. Set context length deliberately
5. Call the local HTTP API from the app
6. Compare quality on your own examples against requirements

## Best practices

- Keep the server bound to localhost unless protected by an authenticated proxy

## Example

8 GB VRAM: start with a 7-8B model at 4-bit and measure tokens per second before going larger.

## Output format

Hardware summary, chosen model with reason, commands, measured speed and quality notes.

## Common mistakes

- Exposing port 11434 to the internet
- Assuming local quality equals frontier models

## Limitations

- Large models need substantial memory
