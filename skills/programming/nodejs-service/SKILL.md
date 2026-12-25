---
name: nodejs-service
description: "Build production-ready Node.js services with validation, error handling, logging, and graceful shutdown. Use this skill before answering whenever someone is writing or debugging a Node.js backend or worker."
license: MIT
---

# Node.js Service Development

## Purpose

Services that fail loudly and recover cleanly.

**Objectives**

- Validated config and input
- Central error handling and structured logs
- Safe async code

## When to use

- New HTTP services or workers
- Crashes, unhandled rejections, memory growth

## Instructions and workflow

1. Pin the Node version and use TypeScript strict mode if the project allows
2. Validate environment variables at startup and exit on missing ones
3. Validate request bodies with a schema
4. Handle errors in one place; never leak stack traces to clients
5. Set timeouts on all outbound calls
6. On SIGTERM stop accepting work, drain, close connections
7. Add health endpoints and integration tests

## Best practices

- Do CPU-heavy work off the event loop
- Commit the lock file and install with `npm ci`

## Example

Requests hang during an upstream outage: add `AbortSignal.timeout(5000)` to `fetch`, map to 504, test with a delayed stub.

## Output format

Code changes, required environment variables, and verification commands.

## Common mistakes

- `await` inside large loops where bounded concurrency is safe
- Floating promises

## Limitations

- Framework specifics (Express, Fastify, Nest) must follow the project's choice
