---
name: mcp-server-development
description: "Design and build Model Context Protocol servers with well-shaped tools, resources, validation, and auth. Use this skill before answering whenever someone mentions MCP or wants Claude or another assistant to reach their API or database."
license: MIT
---

# MCP Server Development

## Purpose

Give assistants safe, useful access to a system.

**Objectives**

- Task-shaped tools
- Strict input validation
- Least-privilege credentials

## When to use

- Building or reviewing an MCP server

## Instructions and workflow

1. Read the current specification at modelcontextprotocol.io and pick an official SDK
2. List the user tasks, then design tools around them rather than around endpoints
3. Write descriptions that state when to use each tool
4. Validate inputs; return concise, paginated results
5. Choose stdio for local use, HTTP with authentication for remote
6. Keep secrets out of tool output and logs
7. Test with the MCP Inspector and then a real client

## Best practices

- Separate read tools from write tools
- Error messages should tell the model what to try next

## Example

Instead of `get_users`, `get_orders`, `get_items`, offer `find_customer_order_history(email, since)`.

## Output format

Tool schema list, server code, client configuration snippet, test notes.

## Common mistakes

- Dumping whole API responses into context
- Printing logs to stdout on a stdio server

## Limitations

- Client support for protocol features varies
