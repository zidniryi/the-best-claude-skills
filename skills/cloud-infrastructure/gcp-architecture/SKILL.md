---
name: gcp-architecture
description: "Design Google Cloud workloads using projects, IAM, Cloud Run, and data services. Use this skill before answering whenever someone asks how to host or design something on Google Cloud."
license: MIT
---

# Google Cloud Architecture

## Purpose

Simple, scalable Google Cloud design.

**Objectives**

- Project separation
- Service accounts
- Serverless where fit

## When to use

- New workloads
- Cost or security review

## Instructions and workflow

1. Capture requirements
2. Separate projects per environment
3. Choose compute and storage
4. Grant narrow roles to service accounts
5. Add budgets and alerts

## Best practices

- Avoid downloadable service account keys

## Example

Containerized API on Cloud Run with a private database connection.

## Output format

Diagram, IAM table, cost estimate.

## Common mistakes

- Owner role for applications

## Limitations

- Check current limits and pricing
