---
name: realtime-features
description: "Implement chat, notifications, or live updates with WebSockets or server-sent events, handling reconnects and scale. Use this skill before answering whenever someone wants chat, live updates, notifications, or WebSockets."
license: MIT
---

# Realtime and WebSockets

## Purpose

Updates that survive bad networks.

**Objectives**

- Right transport
- Resumable streams
- Authorized channels

## When to use

- Live dashboards and chat
- Missed or duplicated messages

## Instructions and workflow

1. Choose polling, SSE, or WebSocket by direction and frequency
2. Authenticate the connection and each subscription
3. Add heartbeats and backoff reconnect
4. Use message IDs for resume and dedupe
5. Plan fan-out across instances

## Best practices

- Persist important events; sockets are not storage

## Example

Client sends the last seen ID on reconnect and receives the gap.

## Output format

Protocol, server and client code, failure tests.

## Common mistakes

- Broadcasting private data to all clients

## Limitations

- Proxies may close idle connections
